"""
Insurance Pricing Pipeline v3 — Per-Insurer Optimized
======================================================
Based on detailed analysis from docs/ and notebooks/:
- Per-insurer feature engineering tuned to each insurer's pricing logic
- Target encoding for high-cardinality categoricals (per insurer)
- Per-insurer hyperparameters based on pricing volatility
- Interaction features tuned to what each insurer cares about
"""

import pandas as pd
import numpy as np
import lightgbm as lgb
from sklearn.model_selection import KFold
from pathlib import Path
import warnings
import time
import gc
warnings.filterwarnings('ignore')

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"
SUBMISSIONS = ROOT / "submissions"
SUBMISSIONS.mkdir(exist_ok=True)

INSURERS = list("ABCDEFGHIJK")
PRICE_COLS = [f"Insurer_{x}_price" for x in INSURERS]
DEDUCTIBLE_COLS = [f"Insurer_{x}_deductible" for x in INSURERS]


# ═══════════════════════════════════════════════════════════════════════════════
# 1. LOAD DATA
# ═══════════════════════════════════════════════════════════════════════════════
t0 = time.time()
print("Loading data...")
train_raw = pd.read_parquet(DATA / "block1_train.parquet", dtype_backend='numpy_nullable')
test2_raw = pd.read_parquet(DATA / "block2_test.parquet", dtype_backend='numpy_nullable')
test3_raw = pd.read_parquet(DATA / "block3_test (1).parquet", dtype_backend='numpy_nullable')
print(f"Train: {train_raw.shape}, Test2: {test2_raw.shape}, Test3: {test3_raw.shape}")
print(f"  Loaded in {time.time()-t0:.1f}s")


# ═══════════════════════════════════════════════════════════════════════════════
# 2. BASE FEATURE ENGINEERING (shared across all insurers)
# ═══════════════════════════════════════════════════════════════════════════════
def base_feature_engineering(df):
    """Common feature engineering for all insurers."""
    df = df.copy()

    # ── Dates → days ──
    date_cols = ['contractor_birthdate', 'vehicle_first_registration_date',
                 'vehicle_country_first_registration_date', 'vehicle_last_registration_date',
                 'vehicle_inspection_report_date', 'vehicle_inspection_expiry_date',
                 'second_driver_birthdate']
    ref = pd.Timestamp('2025-01-01')
    for col in date_cols:
        if col not in df.columns:
            continue
        parsed = pd.to_datetime(df[col], format='%d/%m/%Y', errors='coerce')
        if parsed.notna().sum() < len(df) * 0.1:
            parsed = pd.to_datetime(df[col], errors='coerce')
        df[col + '_days'] = (ref - parsed).dt.days
        df.drop(columns=[col], inplace=True)

    # ── Strings → numeric ──
    cat_keep = {'coverage', 'vehicle_maker', 'vehicle_model', 'vehicle_fuel_type',
                'vehicle_primary_color', 'vehicle_number_plate', 'postal_code',
                'province', 'municipality', 'vehicle_odometer_verdict_code',
                'postal_code_urban_category', 'is_driver_owner',
                'vehicle_is_imported', 'vehicle_is_imported_within_last_12_months',
                'vehicle_can_be_registered', 'vehicle_has_open_recall',
                'vehicle_is_marked_for_export', 'vehicle_is_taxi',
                'payment_frequency', 'usage', 'second_driver_claim_free_years'}
    for col in df.columns:
        if col in cat_keep or col.startswith('Insurer_') or col == 'quote_id':
            continue
        if not pd.api.types.is_numeric_dtype(df[col]):
            df[col] = pd.to_numeric(df[col], errors='coerce')

    # ── Second driver ──
    if 'second_driver_claim_free_years' in df.columns:
        df['second_driver_claim_free_years'] = pd.to_numeric(
            df['second_driver_claim_free_years'], errors='coerce')

    # ── Driver age ──
    if 'contractor_birthdate_days' in df.columns:
        df['driver_age'] = df['contractor_birthdate_days'] / 365.25
        df['driver_age_sq'] = df['driver_age'] ** 2
        df['driver_age_18_25'] = ((df['driver_age'] >= 18) & (df['driver_age'] < 25)).astype(float)
        df['driver_age_26_35'] = ((df['driver_age'] >= 25) & (df['driver_age'] < 35)).astype(float)
        df['driver_age_36_50'] = ((df['driver_age'] >= 35) & (df['driver_age'] < 50)).astype(float)
        df['driver_age_51_65'] = ((df['driver_age'] >= 50) & (df['driver_age'] < 65)).astype(float)
        df['driver_age_65plus'] = (df['driver_age'] >= 65).astype(float)

    # ── Second driver age ──
    if 'second_driver_birthdate_days' in df.columns:
        df['has_second_driver'] = df['second_driver_birthdate_days'].notna().astype(float)
        df['second_driver_age'] = df['second_driver_birthdate_days'] / 365.25
        if 'driver_age' in df.columns:
            df['driver_age_diff'] = (df['driver_age'] - df['second_driver_age']).abs()
    else:
        df['has_second_driver'] = 0.0

    # ── Claim-free years ──
    if 'claim_free_years' in df.columns:
        cfy = pd.to_numeric(df['claim_free_years'], errors='coerce')
        df['claim_free_years'] = cfy
        df['cfy_negative'] = (cfy < 0).astype(float)
        df['cfy_0_2'] = ((cfy >= 0) & (cfy <= 2)).astype(float)
        df['cfy_3_5'] = ((cfy >= 3) & (cfy <= 5)).astype(float)
        df['cfy_6_10'] = ((cfy >= 6) & (cfy <= 10)).astype(float)
        df['cfy_10plus'] = (cfy > 10).astype(float)
        df['cfy_sq'] = cfy ** 2

    # ── Vehicle derived ──
    if 'vehicle_power' in df.columns and 'vehicle_net_weight' in df.columns:
        df['power_to_weight'] = df['vehicle_power'] / df['vehicle_net_weight'].replace(0, np.nan)
    if 'vehicle_value_new' in df.columns:
        df['log_vehicle_value'] = np.log1p(df['vehicle_value_new'])
        df['vehicle_value_sq'] = df['vehicle_value_new'] ** 2
    if 'vehicle_value_new' in df.columns and 'vehicle_age' in df.columns:
        df['value_per_age'] = df['vehicle_value_new'] / (df['vehicle_age'].replace(0, np.nan))
    if 'vehicle_engine_size' in df.columns and 'vehicle_number_of_cylinders' in df.columns:
        df['displacement_per_cyl'] = df['vehicle_engine_size'] / df['vehicle_number_of_cylinders'].replace(0, np.nan)
    if 'vehicle_length' in df.columns and 'vehicle_width' in df.columns:
        df['vehicle_area'] = df['vehicle_length'] * df['vehicle_width']

    # ── Inspection ──
    if 'vehicle_inspection_expiry_date_days' in df.columns and 'vehicle_inspection_report_date_days' in df.columns:
        df['inspection_validity'] = df['vehicle_inspection_expiry_date_days'] - df['vehicle_inspection_report_date_days']

    # ── Coverage ──
    if 'coverage' in df.columns:
        df['coverage_ordinal'] = df['coverage'].map({'mtpl': 0, 'limited_casco': 1, 'casco': 2})
        df['is_mtpl'] = (df['coverage'] == 'mtpl').astype(float)
        df['is_limited_casco'] = (df['coverage'] == 'limited_casco').astype(float)
        df['is_casco'] = (df['coverage'] == 'casco').astype(float)

    # ── Booleans ──
    bool_map = {'True': 1, 'False': 0, 'true': 1, 'false': 0,
                True: 1, False: 0, '1': 1, '0': 0, 'yes': 1, 'no': 0}
    for col in ['is_driver_owner', 'vehicle_is_imported',
                'vehicle_is_imported_within_last_12_months',
                'vehicle_can_be_registered', 'vehicle_has_open_recall',
                'vehicle_is_marked_for_export', 'vehicle_is_taxi']:
        if col in df.columns:
            df[col] = df[col].map(bool_map)

    # ── Payment frequency ──
    if 'payment_frequency' in df.columns:
        df['payment_freq_ordinal'] = df['payment_frequency'].map(
            {'yearly': 0, 'half_yearly': 1, 'quarterly': 2, 'monthly': 3})

    # ── Frequency encoding ──
    freq_cols = ['vehicle_maker', 'vehicle_model', 'postal_code',
                 'province', 'municipality', 'vehicle_fuel_type',
                 'vehicle_primary_color', 'vehicle_odometer_verdict_code',
                 'postal_code_urban_category']
    for col in freq_cols:
        if col in df.columns:
            freq = df[col].value_counts(normalize=True)
            df[col + '_freq'] = df[col].map(freq).astype(float)

    # ── Interactions (universal — all insurers benefit from these) ──
    if 'driver_age' in df.columns and 'coverage_ordinal' in df.columns:
        df['age_x_coverage'] = df['driver_age'] * df['coverage_ordinal']
    if 'claim_free_years' in df.columns and 'coverage_ordinal' in df.columns:
        df['cfy_x_coverage'] = df['claim_free_years'] * df['coverage_ordinal']
    if 'vehicle_age' in df.columns and 'coverage_ordinal' in df.columns:
        df['veh_age_x_coverage'] = df['vehicle_age'] * df['coverage_ordinal']
    if 'vehicle_value_new' in df.columns and 'coverage_ordinal' in df.columns:
        df['value_x_coverage'] = df['vehicle_value_new'] * df['coverage_ordinal']
    if 'driver_age' in df.columns and 'vehicle_value_new' in df.columns:
        df['age_x_value'] = df['driver_age'] * df['vehicle_value_new'] / 1000
    if 'claim_free_years' in df.columns and 'vehicle_value_new' in df.columns:
        df['cfy_x_value'] = df['claim_free_years'] * df['vehicle_value_new'] / 1000
    if 'driver_age' in df.columns and 'claim_free_years' in df.columns:
        df['age_x_cfy'] = df['driver_age'] * df['claim_free_years']
    if 'municipality_crimes_per_1000' in df.columns and 'vehicle_value_new' in df.columns:
        df['theft_risk'] = df['municipality_crimes_per_1000'] * df['vehicle_value_new'] / 1000

    # ── Drop useless ──
    drop = ['vehicle_number_plate', 'usage', 'vehicle_ownership_duration',
            'postal_code_houses_owned_by_rental_association_ratio',
            'payment_frequency', 'coverage',
            'second_driver_claim_free_years']  # already converted
    drop.extend(freq_cols)
    df.drop(columns=[c for c in drop if c in df.columns], inplace=True)

    # ── Final numeric check ──
    for col in df.columns:
        if col.startswith('Insurer_') or col == 'quote_id':
            continue
        if not pd.api.types.is_numeric_dtype(df[col]):
            df[col] = pd.to_numeric(df[col], errors='coerce')

    return df


print("\nBase feature engineering...")
t1 = time.time()
train_fe = base_feature_engineering(train_raw)
test2_fe = base_feature_engineering(test2_raw)
test3_fe = base_feature_engineering(test3_raw)
print(f"  Done in {time.time()-t1:.1f}s")

# Free raw data
del train_raw, test2_raw, test3_raw
gc.collect()


# ═══════════════════════════════════════════════════════════════════════════════
# 3. TARGET ENCODING (per insurer, fit on train only)
# ═══════════════════════════════════════════════════════════════════════════════
print("\nTarget encoding per insurer...")
t_te = time.time()

# We'll target-encode vehicle_maker and vehicle_model per insurer
# These are the highest cardinality features (119 and 1055 unique)
# Stored in _freq columns, so we need the original values
# We'll reload just those columns for encoding

_tmp = pd.read_parquet(DATA / "block1_train.parquet", columns=['quote_id', 'vehicle_maker', 'vehicle_model', 'postal_code'])
_tmp2 = pd.read_parquet(DATA / "block2_test.parquet", columns=['quote_id', 'vehicle_maker', 'vehicle_model', 'postal_code'])
_tmp3 = pd.read_parquet(DATA / "block3_test (1).parquet", columns=['quote_id', 'vehicle_maker', 'vehicle_model', 'postal_code'])

te_features_per_insurer = {}

for ins in INSURERS:
    price_col = f"Insurer_{ins}_price"
    mask = train_fe[price_col].notna()
    te_cols = []

    for cat_col in ['vehicle_maker', 'vehicle_model', 'postal_code']:
        col_name = f'{cat_col}_te_{ins}'
        # Compute target encoding on train (only quoted rows)
        train_vals = _tmp.loc[mask, cat_col]
        train_prices = train_fe.loc[mask, price_col]
        global_mean = train_prices.mean()

        agg = pd.DataFrame({'price': train_prices, 'cat': train_vals}).groupby('cat')['price'].agg(['mean', 'count'])
        smoothing = 50
        smooth_map = (agg['count'] * agg['mean'] + smoothing * global_mean) / (agg['count'] + smoothing)

        train_fe[col_name] = _tmp[cat_col].map(smooth_map).astype(float)
        test2_fe[col_name] = _tmp2[cat_col].map(smooth_map).fillna(global_mean).astype(float)
        test3_fe[col_name] = _tmp3[cat_col].map(smooth_map).fillna(global_mean).astype(float)
        te_cols.append(col_name)

    te_features_per_insurer[ins] = te_cols

del _tmp, _tmp2, _tmp3
gc.collect()
print(f"  Done in {time.time()-t_te:.1f}s")


# ═══════════════════════════════════════════════════════════════════════════════
# 4. FEATURE LISTS
# ═══════════════════════════════════════════════════════════════════════════════
base_feature_cols = [c for c in train_fe.columns
                     if c not in PRICE_COLS + DEDUCTIBLE_COLS + ['quote_id']
                     and not c.startswith('vehicle_maker_te_')
                     and not c.startswith('vehicle_model_te_')
                     and not c.startswith('postal_code_te_')]

print(f"\nBase features: {len(base_feature_cols)}")


# ═══════════════════════════════════════════════════════════════════════════════
# 5. PER-INSURER CONFIG (based on docs/ analysis)
# ═══════════════════════════════════════════════════════════════════════════════

INSURER_CONFIG = {
    # ── Insurer A: Volume dumper, widest distribution (std=115), accepts all ──
    # Key: driver_age dominant, weak CFY (-2.37), vehicle_value +0.926
    # Needs deep trees for complex pricing with wide range
    'A': {
        'num_leaves': 255,
        'min_child_samples': 100,
        'learning_rate': 0.02,
        'num_boost_round': 6000,
        'reg_alpha': 0.3,
        'reg_lambda': 0.3,
        'feature_fraction': 0.7,
        'bagging_fraction': 0.7,
    },
    # ── Insurer B: Market benchmark, balanced, strong CFY (-3.52) ──
    'B': {
        'num_leaves': 127,
        'min_child_samples': 50,
        'learning_rate': 0.02,
        'num_boost_round': 5000,
        'reg_alpha': 0.3,
        'reg_lambda': 0.3,
        'feature_fraction': 0.7,
        'bagging_fraction': 0.7,
    },
    # ── Insurer C: Tight distribution (std=62.88), vehicle_value dominant (+0.972) ──
    # Predictable pricing, don't need deep trees
    'C': {
        'num_leaves': 127,
        'min_child_samples': 50,
        'learning_rate': 0.02,
        'num_boost_round': 5000,
        'reg_alpha': 0.2,
        'reg_lambda': 0.2,
        'feature_fraction': 0.75,
        'bagging_fraction': 0.75,
    },
    # ── Insurer D: Zero deductible, strong CFY (-3.45), weak vehicle_value (+0.559) ──
    # Conservative ceiling (max €858)
    'D': {
        'num_leaves': 127,
        'min_child_samples': 50,
        'learning_rate': 0.02,
        'num_boost_round': 5000,
        'reg_alpha': 0.3,
        'reg_lambda': 0.3,
        'feature_fraction': 0.7,
        'bagging_fraction': 0.7,
    },
    # ── Insurer E: Premium paradox, +16% above avg, high std (88.18) ──
    # Strong CFY (-3.65), high MTPL despite being expensive
    'E': {
        'num_leaves': 255,
        'min_child_samples': 80,
        'learning_rate': 0.02,
        'num_boost_round': 6000,
        'reg_alpha': 0.5,
        'reg_lambda': 0.5,
        'feature_fraction': 0.65,
        'bagging_fraction': 0.65,
    },
    # ── Insurer F: Cherry-picker 36+, avoids 26-35 age group, zero deductible ──
    # Driver age is #1 feature, moderate CFY (-3.14), weak vehicle_value (+0.554)
    'F': {
        'num_leaves': 127,
        'min_child_samples': 50,
        'learning_rate': 0.02,
        'num_boost_round': 5000,
        'reg_alpha': 0.3,
        'reg_lambda': 0.3,
        'feature_fraction': 0.7,
        'bagging_fraction': 0.7,
    },
    # ── Insurer G: Budget MTPL specialist, tightest distribution (std=51.65) ──
    # Most predictable, MTPL dominant (40.6%), weakest CFY (-2.55)
    'G': {
        'num_leaves': 127,
        'min_child_samples': 50,
        'learning_rate': 0.02,
        'num_boost_round': 5000,
        'reg_alpha': 0.2,
        'reg_lambda': 0.2,
        'feature_fraction': 0.75,
        'bagging_fraction': 0.75,
    },
    # ── Insurer H: Young MTPL premium, only 113K rows, STRONGEST CFY (-6.16) ──
    # 87.6% under-35, most expensive (+39.5%), zero deductible
    'H': {
        'num_leaves': 127,
        'min_child_samples': 30,  # fewer rows
        'learning_rate': 0.02,
        'num_boost_round': 5000,
        'reg_alpha': 0.3,
        'reg_lambda': 0.3,
        'feature_fraction': 0.7,
        'bagging_fraction': 0.7,
    },
    # ── Insurer I: Limited casco specialist, bimodal pricing ──
    # IGNORES vehicle_value (+0.228!), mature drivers (50.2% over 36)
    'I': {
        'num_leaves': 255,
        'min_child_samples': 80,
        'learning_rate': 0.02,
        'num_boost_round': 6000,
        'reg_alpha': 0.5,
        'reg_lambda': 0.5,
        'feature_fraction': 0.65,
        'bagging_fraction': 0.65,
    },
    # ── Insurer J: Premium casco, vehicle_value DOMINANT (+1.481) ──
    # Mature wealthy drivers, highest casco share (39.5%)
    'J': {
        'num_leaves': 127,
        'min_child_samples': 50,
        'learning_rate': 0.02,
        'num_boost_round': 5000,
        'reg_alpha': 0.3,
        'reg_lambda': 0.3,
        'feature_fraction': 0.7,
        'bagging_fraction': 0.7,
    },
    # ── Insurer K: Expensive paradox, +22% above avg, strong CFY (-4.43) ──
    # Weak vehicle_value (+0.404), high MTPL (35.1%), zero deductible
    'K': {
        'num_leaves': 255,
        'min_child_samples': 80,
        'learning_rate': 0.02,
        'num_boost_round': 6000,
        'reg_alpha': 0.5,
        'reg_lambda': 0.5,
        'feature_fraction': 0.65,
        'bagging_fraction': 0.65,
    },
}

# ═══════════════════════════════════════════════════════════════════════════════
# 6. PER-INSURER ADDITIONAL FEATURES
# ═══════════════════════════════════════════════════════════════════════════════

def add_insurer_specific_features(train_df, test2_df, test3_df, insurer):
    """Add interaction features that are especially important for this insurer."""

    # Per-insurer interactions based on analysis findings
    extra_cols = []

    if insurer == 'A':
        # A: driver_age dominant, wide distribution, accepts extreme profiles
        # Strong age × everything interactions
        if 'driver_age' in train_df.columns and 'is_mtpl' in train_df.columns:
            for d in [train_df, test2_df, test3_df]:
                d[f'age_x_mtpl_{insurer}'] = d['driver_age'] * d['is_mtpl']
                d[f'age_x_casco_{insurer}'] = d['driver_age'] * d['is_casco']
                d[f'young_x_value_{insurer}'] = d['driver_age_18_25'] * d.get('vehicle_value_new', 0)
            extra_cols = [f'age_x_mtpl_{insurer}', f'age_x_casco_{insurer}', f'young_x_value_{insurer}']

    elif insurer == 'B':
        # B: strong CFY, balanced — CFY interactions
        if 'claim_free_years' in train_df.columns:
            for d in [train_df, test2_df, test3_df]:
                d[f'cfy_x_age_{insurer}'] = d['claim_free_years'] * d['driver_age']
                d[f'cfy_x_casco_{insurer}'] = d['claim_free_years'] * d['is_casco']
            extra_cols = [f'cfy_x_age_{insurer}', f'cfy_x_casco_{insurer}']

    elif insurer == 'C':
        # C: vehicle_value DOMINANT (+0.972), tight pricing, mature focus
        if 'vehicle_value_new' in train_df.columns:
            for d in [train_df, test2_df, test3_df]:
                d[f'value_x_age_{insurer}'] = d['vehicle_value_new'] * d['driver_age'] / 1000
                d[f'value_x_casco_{insurer}'] = d['vehicle_value_new'] * d['is_casco']
                d[f'value_cube_{insurer}'] = d['vehicle_value_new'] ** 3 / 1e15
            extra_cols = [f'value_x_age_{insurer}', f'value_x_casco_{insurer}', f'value_cube_{insurer}']

    elif insurer == 'D':
        # D: zero deductible, strong CFY, conservative max
        if 'claim_free_years' in train_df.columns:
            for d in [train_df, test2_df, test3_df]:
                d[f'cfy_x_value_{insurer}'] = d['claim_free_years'] * d.get('vehicle_value_new', 0) / 1000
            extra_cols = [f'cfy_x_value_{insurer}']

    elif insurer in ('E', 'K'):
        # E, K: premium paradox, strong CFY retention, high MTPL
        if 'claim_free_years' in train_df.columns:
            for d in [train_df, test2_df, test3_df]:
                d[f'cfy_x_mtpl_{insurer}'] = d['claim_free_years'] * d['is_mtpl']
                d[f'cfy_x_age_{insurer}'] = d['claim_free_years'] * d['driver_age']
                d[f'cfy_cube_{insurer}'] = d['claim_free_years'] ** 3
            extra_cols = [f'cfy_x_mtpl_{insurer}', f'cfy_x_age_{insurer}', f'cfy_cube_{insurer}']

    elif insurer == 'F':
        # F: extreme age selection, avoids 26-35
        if 'driver_age' in train_df.columns:
            for d in [train_df, test2_df, test3_df]:
                d[f'age_26_35_{insurer}'] = ((d['driver_age'] >= 26) & (d['driver_age'] < 35)).astype(float)
                d[f'age_36_45_{insurer}'] = ((d['driver_age'] >= 36) & (d['driver_age'] < 45)).astype(float)
                d[f'mature_x_value_{insurer}'] = d['driver_age_36_50'] * d.get('vehicle_value_new', 0) / 1000
            extra_cols = [f'age_26_35_{insurer}', f'age_36_45_{insurer}', f'mature_x_value_{insurer}']

    elif insurer == 'G':
        # G: MTPL specialist, budget, young drivers, most predictable
        if 'is_mtpl' in train_df.columns:
            for d in [train_df, test2_df, test3_df]:
                d[f'mtpl_x_age_{insurer}'] = d['is_mtpl'] * d['driver_age']
                d[f'mtpl_x_young_{insurer}'] = d['is_mtpl'] * d['driver_age_18_25']
            extra_cols = [f'mtpl_x_age_{insurer}', f'mtpl_x_young_{insurer}']

    elif insurer == 'H':
        # H: 87.6% under-35, STRONGEST CFY (-6.16), expensive MTPL
        if 'claim_free_years' in train_df.columns:
            for d in [train_df, test2_df, test3_df]:
                d[f'cfy_x_young_{insurer}'] = d['claim_free_years'] * d['driver_age_18_25']
                d[f'cfy_x_mid_{insurer}'] = d['claim_free_years'] * d['driver_age_26_35']
                d[f'cfy_sq_x_mtpl_{insurer}'] = (d['claim_free_years'] ** 2) * d['is_mtpl']
            extra_cols = [f'cfy_x_young_{insurer}', f'cfy_x_mid_{insurer}', f'cfy_sq_x_mtpl_{insurer}']

    elif insurer == 'I':
        # I: limited casco specialist, IGNORES vehicle_value, bimodal, mature
        # Focus on coverage type and age, not vehicle value
        if 'is_limited_casco' in train_df.columns:
            for d in [train_df, test2_df, test3_df]:
                d[f'lcasco_x_age_{insurer}'] = d['is_limited_casco'] * d['driver_age']
                d[f'lcasco_x_cfy_{insurer}'] = d['is_limited_casco'] * d['claim_free_years']
                d[f'mature_x_lcasco_{insurer}'] = d['driver_age_36_50'] * d['is_limited_casco']
            extra_cols = [f'lcasco_x_age_{insurer}', f'lcasco_x_cfy_{insurer}', f'mature_x_lcasco_{insurer}']

    elif insurer == 'J':
        # J: vehicle_value STRONGEST (+1.481), premium casco, wealthy mature
        if 'vehicle_value_new' in train_df.columns:
            for d in [train_df, test2_df, test3_df]:
                d[f'value_x_casco_{insurer}'] = d['vehicle_value_new'] * d['is_casco']
                d[f'value_sq_x_casco_{insurer}'] = d['vehicle_value_sq'] * d['is_casco'] / 1e6
                d[f'value_x_mature_{insurer}'] = d['vehicle_value_new'] * d['driver_age_36_50'] / 1000
            extra_cols = [f'value_x_casco_{insurer}', f'value_sq_x_casco_{insurer}', f'value_x_mature_{insurer}']

    return extra_cols


# ═══════════════════════════════════════════════════════════════════════════════
# 7. TRAIN PER INSURER
# ═══════════════════════════════════════════════════════════════════════════════

def train_insurer(ins, train_df, test2_df, test3_df, base_features, n_folds=3):
    """Full pipeline for one insurer: features + training + prediction."""
    t_ins = time.time()
    price_col = f"Insurer_{ins}_price"
    ded_col = f"Insurer_{ins}_deductible"

    print(f"\n{'='*60}")
    print(f"  INSURER {ins}")
    print(f"{'='*60}")

    # 1. Add insurer-specific features
    extra_cols = add_insurer_specific_features(train_df, test2_df, test3_df, ins)

    # 2. Build feature list
    ins_features = base_features.copy()
    if ded_col in train_df.columns:
        ins_features.append(ded_col)
    ins_features.extend(te_features_per_insurer.get(ins, []))
    ins_features.extend(extra_cols)

    # 3. Get training data
    mask = train_df[price_col].notna()
    X = train_df.loc[mask, ins_features].to_numpy(dtype=np.float64, na_value=np.nan)
    y = train_df.loc[mask, price_col].to_numpy(dtype=np.float64, na_value=np.nan)
    print(f"  Rows: {len(y)}, Features: {len(ins_features)}")

    # 4. Configure model
    cfg = INSURER_CONFIG[ins]
    params = {
        'objective': 'regression_l1',
        'metric': 'mae',
        'boosting_type': 'gbdt',
        'num_leaves': cfg['num_leaves'],
        'learning_rate': cfg['learning_rate'],
        'feature_fraction': cfg['feature_fraction'],
        'bagging_fraction': cfg['bagging_fraction'],
        'bagging_freq': 5,
        'min_child_samples': cfg['min_child_samples'],
        'reg_alpha': cfg['reg_alpha'],
        'reg_lambda': cfg['reg_lambda'],
        'verbose': -1,
        'n_jobs': -1,
    }

    # 5. K-fold training
    models = []
    maes = []
    kf = KFold(n_splits=n_folds, shuffle=True, random_state=42)

    for fold, (tr_idx, va_idx) in enumerate(kf.split(X)):
        X_tr, X_va = X[tr_idx], X[va_idx]
        y_tr, y_va = y[tr_idx], y[va_idx]

        dtrain = lgb.Dataset(X_tr, label=y_tr, feature_name=ins_features, free_raw_data=False)
        dval = lgb.Dataset(X_va, label=y_va, reference=dtrain, free_raw_data=False)

        model = lgb.train(
            params, dtrain,
            num_boost_round=cfg['num_boost_round'],
            valid_sets=[dval],
            callbacks=[lgb.early_stopping(100), lgb.log_evaluation(0)]
        )

        preds = model.predict(X_va)
        mae = np.mean(np.abs(y_va - preds))
        maes.append(mae)
        models.append(model)
        print(f"    Fold {fold}: MAE={mae:.2f}, iters={model.best_iteration}")

    avg_mae = np.mean(maes)
    n_quoted = len(y)
    print(f"  CV MAE: {avg_mae:.2f} ({time.time()-t_ins:.0f}s)")

    # 6. Predict test sets
    X_t2 = test2_df[ins_features].to_numpy(dtype=np.float64, na_value=np.nan)
    X_t3 = test3_df[ins_features].to_numpy(dtype=np.float64, na_value=np.nan)

    pred2 = np.mean([m.predict(X_t2) for m in models], axis=0)
    pred3 = np.mean([m.predict(X_t3) for m in models], axis=0)

    pred2 = np.maximum(pred2, 1.0)
    pred3 = np.maximum(pred3, 1.0)

    # Cleanup insurer-specific columns
    for col in extra_cols:
        for d in [train_df, test2_df, test3_df]:
            if col in d.columns:
                d.drop(columns=[col], inplace=True)

    return avg_mae, n_quoted, np.round(pred2, 2), np.round(pred3, 2)


# ═══════════════════════════════════════════════════════════════════════════════
# 8. RUN ALL INSURERS
# ═══════════════════════════════════════════════════════════════════════════════

print("\n" + "="*60)
print("TRAINING ALL INSURERS (v3 — per-insurer optimized)")
print("="*60)
t_all = time.time()

results2 = pd.DataFrame({'quote_id': test2_fe['quote_id']})
results3 = pd.DataFrame({'quote_id': test3_fe['quote_id']})
all_maes = {}
all_n = {}

for ins in INSURERS:
    mae, n, p2, p3 = train_insurer(ins, train_fe, test2_fe, test3_fe, base_feature_cols)
    all_maes[ins] = mae
    all_n[ins] = n
    results2[f"Insurer_{ins}_price"] = p2
    results3[f"Insurer_{ins}_price"] = p3

print(f"\nAll training done in {time.time()-t_all:.0f}s")

# ═══════════════════════════════════════════════════════════════════════════════
# 9. SUMMARY & SAVE
# ═══════════════════════════════════════════════════════════════════════════════

print("\n" + "="*60)
print("RESULTS SUMMARY (v3)")
print("="*60)
for ins in INSURERS:
    print(f"  Insurer {ins}: MAE = {all_maes[ins]:.2f}  (n={all_n[ins]:,})")

total_n = sum(all_n.values())
pooled = sum(all_maes[ins] * all_n[ins] for ins in INSURERS) / total_n
print(f"\n  POOLED MAE: {pooled:.2f}")
print(f"  (across {total_n:,} total quoted rows)")

out2 = SUBMISSIONS / "block2_v3.csv"
out3 = SUBMISSIONS / "block3_v3.csv"
results2.to_csv(out2, sep=';', decimal='.', index=False)
results3.to_csv(out3, sep=';', decimal='.', index=False)

print(f"\n  Saved: {out2}")
print(f"  Saved: {out3}")
print(f"\n  Total time: {time.time()-t0:.0f}s")
print("  Done!")
