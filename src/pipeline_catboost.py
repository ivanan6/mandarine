"""
Insurance Pricing Pipeline — CatBoost on Apple Metal GPU
=========================================================
Same feature engineering as v3 but uses CatBoost with:
- Native categorical feature handling (no encoding needed)
- Apple Metal GPU acceleration
- Ordered boosting (less overfitting)
"""

import pandas as pd
import numpy as np
from catboost import CatBoostRegressor, Pool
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
# 2. FEATURE ENGINEERING (CatBoost version — keep categoricals as-is)
# ═══════════════════════════════════════════════════════════════════════════════
# CatBoost handles categoricals natively, so we keep them as strings
# instead of frequency encoding

CATEGORICAL_FEATURES = [
    'vehicle_maker', 'vehicle_model', 'vehicle_fuel_type',
    'vehicle_primary_color', 'postal_code', 'province', 'municipality',
    'vehicle_odometer_verdict_code', 'postal_code_urban_category'
]


def engineer_features_catboost(df):
    """Feature engineering for CatBoost — keeps categoricals as strings."""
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

    # ── Strings → numeric (except categoricals for CatBoost) ──
    cat_keep = set(CATEGORICAL_FEATURES) | {
        'coverage', 'is_driver_owner', 'vehicle_is_imported',
        'vehicle_is_imported_within_last_12_months',
        'vehicle_can_be_registered', 'vehicle_has_open_recall',
        'vehicle_is_marked_for_export', 'vehicle_is_taxi',
        'payment_frequency', 'usage', 'second_driver_claim_free_years'}

    for col in df.columns:
        if col in cat_keep or col.startswith('Insurer_') or col == 'quote_id':
            continue
        if not pd.api.types.is_numeric_dtype(df[col]):
            df[col] = pd.to_numeric(df[col], errors='coerce')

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

    # ── Second driver ──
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
        df['value_per_age'] = df['vehicle_value_new'] / df['vehicle_age'].replace(0, np.nan)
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

    # ── Interactions ──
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

    # ── Drop useless (but keep categoricals!) ──
    drop = ['vehicle_number_plate', 'usage', 'vehicle_ownership_duration',
            'postal_code_houses_owned_by_rental_association_ratio',
            'payment_frequency', 'coverage',
            'second_driver_claim_free_years']
    df.drop(columns=[c for c in drop if c in df.columns], inplace=True)

    # ── Fill NaN in categorical columns with "missing" (CatBoost needs this) ──
    for col in CATEGORICAL_FEATURES:
        if col in df.columns:
            df[col] = df[col].fillna('_missing_').astype(str)

    # ── Final numeric check for non-categorical columns ──
    for col in df.columns:
        if col.startswith('Insurer_') or col == 'quote_id' or col in CATEGORICAL_FEATURES:
            continue
        if not pd.api.types.is_numeric_dtype(df[col]):
            df[col] = pd.to_numeric(df[col], errors='coerce')

    return df


print("\nFeature engineering...")
t1 = time.time()
train_fe = engineer_features_catboost(train_raw)
test2_fe = engineer_features_catboost(test2_raw)
test3_fe = engineer_features_catboost(test3_raw)
print(f"  Done in {time.time()-t1:.1f}s")

del train_raw, test2_raw, test3_raw
gc.collect()


# ═══════════════════════════════════════════════════════════════════════════════
# 3. FEATURE LISTS
# ═══════════════════════════════════════════════════════════════════════════════
base_features = [c for c in train_fe.columns
                 if c not in PRICE_COLS + DEDUCTIBLE_COLS + ['quote_id']]

# Find which base features are categorical
cat_feature_indices = [i for i, c in enumerate(base_features) if c in CATEGORICAL_FEATURES]

print(f"\nBase features: {len(base_features)}")
print(f"Categorical features: {len(cat_feature_indices)} — {[base_features[i] for i in cat_feature_indices]}")


# ═══════════════════════════════════════════════════════════════════════════════
# 4. PER-INSURER CONFIG
# ═══════════════════════════════════════════════════════════════════════════════

INSURER_CONFIG = {
    'A': {'depth': 8, 'iterations': 5000, 'l2_leaf_reg': 3, 'learning_rate': 0.03},
    'B': {'depth': 7, 'iterations': 4000, 'l2_leaf_reg': 3, 'learning_rate': 0.03},
    'C': {'depth': 7, 'iterations': 4000, 'l2_leaf_reg': 2, 'learning_rate': 0.03},
    'D': {'depth': 7, 'iterations': 4000, 'l2_leaf_reg': 3, 'learning_rate': 0.03},
    'E': {'depth': 8, 'iterations': 5000, 'l2_leaf_reg': 5, 'learning_rate': 0.03},
    'F': {'depth': 7, 'iterations': 4000, 'l2_leaf_reg': 3, 'learning_rate': 0.03},
    'G': {'depth': 7, 'iterations': 4000, 'l2_leaf_reg': 2, 'learning_rate': 0.03},
    'H': {'depth': 7, 'iterations': 4000, 'l2_leaf_reg': 3, 'learning_rate': 0.03},
    'I': {'depth': 8, 'iterations': 5000, 'l2_leaf_reg': 5, 'learning_rate': 0.03},
    'J': {'depth': 7, 'iterations': 4000, 'l2_leaf_reg': 3, 'learning_rate': 0.03},
    'K': {'depth': 8, 'iterations': 5000, 'l2_leaf_reg': 5, 'learning_rate': 0.03},
}


# ═══════════════════════════════════════════════════════════════════════════════
# 5. TRAIN PER INSURER
# ═══════════════════════════════════════════════════════════════════════════════

def train_insurer(ins, train_df, test2_df, test3_df, features, cat_indices, n_folds=3):
    """Train CatBoost for one insurer on Apple Metal GPU."""
    t_ins = time.time()
    price_col = f"Insurer_{ins}_price"
    ded_col = f"Insurer_{ins}_deductible"

    print(f"\n{'='*60}")
    print(f"  INSURER {ins}")
    print(f"{'='*60}")

    # Build feature list with insurer's deductible
    ins_features = features.copy()
    ins_cat_indices = cat_indices.copy()
    if ded_col in train_df.columns:
        ins_features.append(ded_col)
        # deductible is numeric, no need to add to cat_indices

    # Get training data
    mask = train_df[price_col].notna()
    X_all = train_df.loc[mask, ins_features].copy()
    y_all = train_df.loc[mask, price_col].to_numpy(dtype=np.float64, na_value=np.nan)
    print(f"  Rows: {len(y_all)}, Features: {len(ins_features)}, Cat: {len(ins_cat_indices)}")

    # Config
    cfg = INSURER_CONFIG[ins]

    models = []
    maes = []
    kf = KFold(n_splits=n_folds, shuffle=True, random_state=42)

    for fold, (tr_idx, va_idx) in enumerate(kf.split(X_all)):
        X_tr = X_all.iloc[tr_idx]
        X_va = X_all.iloc[va_idx]
        y_tr = y_all[tr_idx]
        y_va = y_all[va_idx]

        model = CatBoostRegressor(
            iterations=cfg['iterations'],
            depth=cfg['depth'],
            learning_rate=cfg['learning_rate'],
            l2_leaf_reg=cfg['l2_leaf_reg'],
            loss_function='MAE',
            eval_metric='MAE',
            cat_features=ins_cat_indices,
            task_type='GPU',
            devices='0',
            random_seed=42,
            verbose=0,
            early_stopping_rounds=100,
            bootstrap_type='MVS',
            subsample=0.7,
        )

        model.fit(
            X_tr, y_tr,
            eval_set=(X_va, y_va),
            verbose=0
        )

        preds = model.predict(X_va)
        mae = np.mean(np.abs(y_va - preds))
        maes.append(mae)
        models.append(model)
        print(f"    Fold {fold}: MAE={mae:.2f}, iters={model.best_iteration_}")

    avg_mae = np.mean(maes)
    n_quoted = len(y_all)
    print(f"  CV MAE: {avg_mae:.2f} ({time.time()-t_ins:.0f}s)")

    # Predict
    X_t2 = test2_df[ins_features].copy()
    X_t3 = test3_df[ins_features].copy()

    pred2 = np.mean([m.predict(X_t2) for m in models], axis=0)
    pred3 = np.mean([m.predict(X_t3) for m in models], axis=0)
    pred2 = np.maximum(pred2, 1.0)
    pred3 = np.maximum(pred3, 1.0)

    return avg_mae, n_quoted, np.round(pred2, 2), np.round(pred3, 2)


# ═══════════════════════════════════════════════════════════════════════════════
# 6. RUN ALL
# ═══════════════════════════════════════════════════════════════════════════════

print("\n" + "="*60)
print("TRAINING ALL INSURERS (CatBoost GPU)")
print("="*60)
t_all = time.time()

results2 = pd.DataFrame({'quote_id': test2_fe['quote_id']})
results3 = pd.DataFrame({'quote_id': test3_fe['quote_id']})
all_maes = {}
all_n = {}

for ins in INSURERS:
    mae, n, p2, p3 = train_insurer(ins, train_fe, test2_fe, test3_fe, base_features, cat_feature_indices)
    all_maes[ins] = mae
    all_n[ins] = n
    results2[f"Insurer_{ins}_price"] = p2
    results3[f"Insurer_{ins}_price"] = p3

print(f"\nAll training done in {time.time()-t_all:.0f}s")

# ═══════════════════════════════════════════════════════════════════════════════
# 7. SUMMARY & SAVE
# ═══════════════════════════════════════════════════════════════════════════════

print("\n" + "="*60)
print("RESULTS SUMMARY (CatBoost GPU)")
print("="*60)
for ins in INSURERS:
    print(f"  Insurer {ins}: MAE = {all_maes[ins]:.2f}  (n={all_n[ins]:,})")

total_n = sum(all_n.values())
pooled = sum(all_maes[ins] * all_n[ins] for ins in INSURERS) / total_n
print(f"\n  POOLED MAE: {pooled:.2f}")

out2 = SUBMISSIONS / "block2_catboost.csv"
out3 = SUBMISSIONS / "block3_catboost.csv"
results2.to_csv(out2, sep=';', decimal='.', index=False)
results3.to_csv(out3, sep=';', decimal='.', index=False)

print(f"\n  Saved: {out2}")
print(f"  Saved: {out3}")
print(f"\n  Total time: {time.time()-t0:.0f}s")
print("  Done!")
