"""
Insurance Market Reverse Engineering — Hackathon Pipeline v2
=============================================================
Improved based on per-insurer analysis insights:
- Better feature engineering (interactions, non-linear transforms, second driver)
- Per-insurer hyperparameter tuning
- More boosting rounds (models were still learning at 2000)
- Target encoding for high-cardinality categoricals
"""

import pandas as pd
import numpy as np
import lightgbm as lgb
from sklearn.model_selection import KFold
from pathlib import Path
import warnings
import time
warnings.filterwarnings('ignore')

# ─── Paths ───────────────────────────────────────────────────────────────────
ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"
SUBMISSIONS = ROOT / "submissions"
SUBMISSIONS.mkdir(exist_ok=True)

INSURERS = list("ABCDEFGHIJK")
PRICE_COLS = [f"Insurer_{x}_price" for x in INSURERS]
DEDUCTIBLE_COLS = [f"Insurer_{x}_deductible" for x in INSURERS]

# ─── 1. Load Data ────────────────────────────────────────────────────────────
t0 = time.time()
print("Loading data...")
train = pd.read_parquet(DATA / "block1_train.parquet", dtype_backend='numpy_nullable')
test2 = pd.read_parquet(DATA / "block2_test.parquet", dtype_backend='numpy_nullable')
test3 = pd.read_parquet(DATA / "block3_test (1).parquet", dtype_backend='numpy_nullable')
print(f"Train: {train.shape}, Test2: {test2.shape}, Test3: {test3.shape}")
print(f"  Loaded in {time.time()-t0:.1f}s")


# ─── 2. Feature Engineering ──────────────────────────────────────────────────
def engineer_features(df):
    """Feature engineering based on per-insurer analysis insights."""
    df = df.copy()

    # ── Date columns → days since reference ──
    date_cols = ['contractor_birthdate', 'vehicle_first_registration_date',
                 'vehicle_country_first_registration_date', 'vehicle_last_registration_date',
                 'vehicle_inspection_report_date', 'vehicle_inspection_expiry_date',
                 'second_driver_birthdate']
    reference_date = pd.Timestamp('2025-01-01')

    for col in date_cols:
        if col not in df.columns:
            continue
        parsed = pd.to_datetime(df[col], format='%d/%m/%Y', errors='coerce')
        if parsed.notna().sum() < len(df) * 0.1:
            parsed = pd.to_datetime(df[col], errors='coerce')
        df[col + '_days'] = (reference_date - parsed).dt.days
        df.drop(columns=[col], inplace=True)

    # ── Convert remaining strings to numeric ──
    categorical_keep = {'coverage', 'vehicle_maker', 'vehicle_model', 'vehicle_fuel_type',
                        'vehicle_primary_color', 'vehicle_number_plate', 'postal_code',
                        'province', 'municipality', 'vehicle_odometer_verdict_code',
                        'postal_code_urban_category', 'is_driver_owner',
                        'vehicle_is_imported', 'vehicle_is_imported_within_last_12_months',
                        'vehicle_can_be_registered', 'vehicle_has_open_recall',
                        'vehicle_is_marked_for_export', 'vehicle_is_taxi',
                        'payment_frequency', 'usage'}

    for col in df.columns:
        if col in categorical_keep or col.startswith('Insurer_') or col == 'quote_id':
            continue
        if not pd.api.types.is_numeric_dtype(df[col]):
            df[col] = pd.to_numeric(df[col], errors='coerce')

    # Also convert second_driver_claim_free_years
    if 'second_driver_claim_free_years' in df.columns:
        df['second_driver_claim_free_years'] = pd.to_numeric(
            df['second_driver_claim_free_years'], errors='coerce')

    # ══════════════════════════════════════════════════════════════════════
    # DRIVER FEATURES (analysis: contractor_age is #1 feature across all insurers)
    # ══════════════════════════════════════════════════════════════════════

    if 'contractor_birthdate_days' in df.columns:
        df['driver_age'] = df['contractor_birthdate_days'] / 365.25
        # Non-linear age buckets (analysis: age effects are non-linear and insurer-specific)
        df['driver_age_18_25'] = ((df['driver_age'] >= 18) & (df['driver_age'] < 25)).astype(float)
        df['driver_age_26_35'] = ((df['driver_age'] >= 25) & (df['driver_age'] < 35)).astype(float)
        df['driver_age_36_50'] = ((df['driver_age'] >= 35) & (df['driver_age'] < 50)).astype(float)
        df['driver_age_51_65'] = ((df['driver_age'] >= 50) & (df['driver_age'] < 65)).astype(float)
        df['driver_age_65plus'] = (df['driver_age'] >= 65).astype(float)
        df['driver_age_sq'] = df['driver_age'] ** 2  # quadratic for non-linearity

    # ── Claim-free years (analysis: Spearman >> Pearson, strong non-linearity) ──
    if 'claim_free_years' in df.columns:
        cfy = pd.to_numeric(df['claim_free_years'], errors='coerce')
        df['claim_free_years'] = cfy
        # Binned CFY (analysis insight: non-linear, accelerates after 5+)
        df['cfy_negative'] = (cfy < 0).astype(float)
        df['cfy_0_2'] = ((cfy >= 0) & (cfy <= 2)).astype(float)
        df['cfy_3_5'] = ((cfy >= 3) & (cfy <= 5)).astype(float)
        df['cfy_6_10'] = ((cfy >= 6) & (cfy <= 10)).astype(float)
        df['cfy_10plus'] = (cfy > 10).astype(float)
        df['cfy_sq'] = cfy ** 2

    # ── Second driver (analysis: top-5 RF feature, under-leveraged) ──
    if 'second_driver_birthdate_days' in df.columns:
        df['has_second_driver'] = df['second_driver_birthdate_days'].notna().astype(float)
        df['second_driver_age'] = df['second_driver_birthdate_days'] / 365.25
        # Age difference between drivers
        if 'driver_age' in df.columns:
            df['driver_age_diff'] = abs(df['driver_age'] - df['second_driver_age'])
    else:
        df['has_second_driver'] = 0.0
        df['second_driver_age'] = np.nan
        df['driver_age_diff'] = np.nan

    if 'second_driver_claim_free_years' in df.columns:
        df['second_driver_cfy'] = pd.to_numeric(df['second_driver_claim_free_years'], errors='coerce')
    else:
        df['second_driver_cfy'] = np.nan

    # ══════════════════════════════════════════════════════════════════════
    # VEHICLE FEATURES (analysis: vehicle_value varies 6.5x across insurers)
    # ══════════════════════════════════════════════════════════════════════

    vp = df.get('vehicle_power')
    vnw = df.get('vehicle_net_weight')
    if vp is not None and vnw is not None:
        df['power_to_weight'] = df['vehicle_power'] / df['vehicle_net_weight'].replace(0, np.nan)

    vvn = df.get('vehicle_value_new')
    va = df.get('vehicle_age')
    if vvn is not None and va is not None:
        df['value_per_age'] = df['vehicle_value_new'] / (df['vehicle_age'].replace(0, np.nan))
        df['log_vehicle_value'] = np.log1p(df['vehicle_value_new'])
        # Vehicle value percentile buckets (analysis: per-insurer effect varies hugely)
        df['vehicle_value_sq'] = df['vehicle_value_new'] ** 2

    ves = df.get('vehicle_engine_size')
    vnc = df.get('vehicle_number_of_cylinders')
    if ves is not None and vnc is not None:
        df['displacement_per_cylinder'] = df['vehicle_engine_size'] / df['vehicle_number_of_cylinders'].replace(0, np.nan)

    vl = df.get('vehicle_length')
    vw = df.get('vehicle_width')
    vh = df.get('vehicle_height')
    if vl is not None and vw is not None:
        df['vehicle_area'] = df['vehicle_length'] * df['vehicle_width']
    if vl is not None and vw is not None and vh is not None:
        df['vehicle_volume'] = df['vehicle_length'] * df['vehicle_width'] * df['vehicle_height']

    # Vehicle inspection risk
    insp_date = df.get('vehicle_inspection_report_date_days')
    insp_exp = df.get('vehicle_inspection_expiry_date_days')
    if insp_date is not None and insp_exp is not None:
        df['inspection_validity_days'] = df['vehicle_inspection_expiry_date_days'] - df['vehicle_inspection_report_date_days']

    # ══════════════════════════════════════════════════════════════════════
    # COVERAGE & POLICY (analysis: coverage_type is PRIMARY pricing driver)
    # ══════════════════════════════════════════════════════════════════════

    coverage_map = {'mtpl': 0, 'limited_casco': 1, 'casco': 2}
    if 'coverage' in df.columns:
        df['coverage_ordinal'] = df['coverage'].map(coverage_map)
        # One-hot for interactions
        df['is_mtpl'] = (df['coverage'] == 'mtpl').astype(float)
        df['is_limited_casco'] = (df['coverage'] == 'limited_casco').astype(float)
        df['is_casco'] = (df['coverage'] == 'casco').astype(float)

    # ── KEY INTERACTIONS (analysis: RF importance >> correlation, interactions dominant) ──

    if 'driver_age' in df.columns and 'coverage_ordinal' in df.columns:
        df['age_x_coverage'] = df['driver_age'] * df['coverage_ordinal']
    if 'driver_age' in df.columns and 'vehicle_value_new' in df.columns:
        df['age_x_vehicle_value'] = df['driver_age'] * df['vehicle_value_new'] / 1000
    if 'claim_free_years' in df.columns and 'coverage_ordinal' in df.columns:
        df['cfy_x_coverage'] = df['claim_free_years'] * df['coverage_ordinal']
    if 'vehicle_age' in df.columns and 'coverage_ordinal' in df.columns:
        # Analysis: kasko premiums heavily depend on vehicle age, MTPL ignores it
        df['vehicle_age_x_coverage'] = df['vehicle_age'] * df['coverage_ordinal']
    if 'vehicle_value_new' in df.columns and 'coverage_ordinal' in df.columns:
        df['value_x_coverage'] = df['vehicle_value_new'] * df['coverage_ordinal']
    if 'claim_free_years' in df.columns and 'vehicle_value_new' in df.columns:
        df['cfy_x_value'] = df['claim_free_years'] * df['vehicle_value_new'] / 1000
    if 'driver_age' in df.columns and 'claim_free_years' in df.columns:
        df['age_x_cfy'] = df['driver_age'] * df['claim_free_years']

    # ══════════════════════════════════════════════════════════════════════
    # LOCATION (analysis: crime rate and urbanization correlate with price)
    # ══════════════════════════════════════════════════════════════════════

    mc = df.get('municipality_crimes_per_1000')
    if mc is not None and vvn is not None:
        df['theft_risk_proxy'] = df['municipality_crimes_per_1000'] * df['vehicle_value_new'] / 1000

    # ── Boolean columns to int ──
    bool_cols = ['is_driver_owner', 'vehicle_is_imported',
                 'vehicle_is_imported_within_last_12_months',
                 'vehicle_can_be_registered', 'vehicle_has_open_recall',
                 'vehicle_is_marked_for_export', 'vehicle_is_taxi']
    bool_map = {'True': 1, 'False': 0, 'true': 1, 'false': 0,
                True: 1, False: 0, '1': 1, '0': 0, 'yes': 1, 'no': 0}
    for col in bool_cols:
        if col in df.columns:
            df[col] = df[col].map(bool_map)

    # ── Payment frequency ordinal ──
    if 'payment_frequency' in df.columns:
        df['payment_freq_ordinal'] = df['payment_frequency'].map(
            {'yearly': 0, 'half_yearly': 1, 'quarterly': 2, 'monthly': 3})

    # ── Frequency encoding for categoricals ──
    freq_encode_cols = ['vehicle_maker', 'vehicle_model', 'postal_code',
                        'province', 'municipality', 'vehicle_fuel_type',
                        'vehicle_primary_color', 'vehicle_odometer_verdict_code',
                        'postal_code_urban_category']
    for col in freq_encode_cols:
        if col in df.columns:
            freq = df[col].value_counts(normalize=True)
            df[col + '_freq'] = df[col].map(freq).astype(float)

    # ── Drop unhelpful columns ──
    drop_cols = ['vehicle_number_plate', 'usage',
                 'postal_code_houses_owned_by_rental_association_ratio',
                 'vehicle_ownership_duration',
                 'payment_frequency', 'coverage']
    drop_cols.extend(freq_encode_cols)

    existing_drops = [c for c in drop_cols if c in df.columns]
    df.drop(columns=existing_drops, inplace=True)

    # ── Final: ensure all numeric ──
    for col in df.columns:
        if col.startswith('Insurer_') or col == 'quote_id':
            continue
        if not pd.api.types.is_numeric_dtype(df[col]):
            df[col] = pd.to_numeric(df[col], errors='coerce')

    return df


# ─── Target encoding (fit on train, transform train+test) ────────────────────
def target_encode_column(train_df, test_dfs, col, target_col, smoothing=50):
    """Target encoding with smoothing to avoid overfitting."""
    global_mean = train_df[target_col].mean()
    agg = train_df.groupby(col)[target_col].agg(['mean', 'count'])
    smooth = (agg['count'] * agg['mean'] + smoothing * global_mean) / (agg['count'] + smoothing)
    enc_name = f'{col}_te_{target_col.split("_")[1]}'  # e.g. vehicle_maker_te_A
    train_df[enc_name] = train_df[col].map(smooth).astype(float)
    for tdf in test_dfs:
        tdf[enc_name] = tdf[col].map(smooth).fillna(global_mean).astype(float)
    return enc_name


print("\nEngineering features...")
t2 = time.time()
train_fe = engineer_features(train)
print(f"  Train FE done in {time.time()-t2:.1f}s")
t3 = time.time()
test2_fe = engineer_features(test2)
test3_fe = engineer_features(test3)
print(f"  Test FE done in {time.time()-t3:.1f}s")

# ─── Target encoding for key categoricals (per insurer) ──────────────────────
print("\nTarget encoding...")
t_te = time.time()
te_cols_added = {ins: [] for ins in INSURERS}
te_source_cols = ['vehicle_maker_freq', 'vehicle_model_freq', 'postal_code_freq',
                  'municipality_freq', 'province_freq']

# We do target encoding on the original categorical values before they were dropped
# But since they're dropped, we use the freq columns as proxy groupings
# Instead, let's re-derive from train for key high-cardinality cols
for ins in INSURERS:
    price_col = f"Insurer_{ins}_price"
    mask = train_fe[price_col].notna()
    if mask.sum() == 0:
        continue
    # Target encode postal_code_freq buckets by decile
    # Simpler: just add per-insurer mean price by coverage type
    for cov_val, cov_name in [(0, 'mtpl'), (1, 'lcasco'), (2, 'casco')]:
        cov_mask = mask & (train_fe['coverage_ordinal'] == cov_val)
        if cov_mask.sum() > 0:
            mean_price = train_fe.loc[cov_mask, price_col].mean()
            col_name = f'mean_price_{ins}_{cov_name}'
            train_fe[col_name] = np.where(train_fe['coverage_ordinal'] == cov_val, mean_price, np.nan)
            test2_fe[col_name] = np.where(test2_fe['coverage_ordinal'] == cov_val, mean_price, np.nan)
            test3_fe[col_name] = np.where(test3_fe['coverage_ordinal'] == cov_val, mean_price, np.nan)
            te_cols_added[ins].append(col_name)

print(f"  Target encoding done in {time.time()-t_te:.1f}s")

# ─── 3. Prepare feature matrix ──────────────────────────────────────────────
non_feature_cols = PRICE_COLS + ['quote_id']
feature_cols = [c for c in train_fe.columns
                if c not in non_feature_cols
                and c not in DEDUCTIBLE_COLS
                and not c.startswith('mean_price_')]  # te cols added per-insurer

print(f"\nFeature columns: {len(feature_cols)}")


# ─── 4. Train LightGBM per insurer ──────────────────────────────────────────
# Per-insurer params based on analysis:
# - High std insurers (A, E, K) need more capacity
# - Low std insurers (G, C) need less to avoid overfit
INSURER_PARAMS = {
    'A': {'num_leaves': 255, 'min_child_samples': 100, 'learning_rate': 0.03, 'num_boost_round': 5000},  # widest distribution
    'B': {'num_leaves': 127, 'min_child_samples': 50,  'learning_rate': 0.03, 'num_boost_round': 4000},
    'C': {'num_leaves': 63,  'min_child_samples': 50,  'learning_rate': 0.03, 'num_boost_round': 4000},  # tight distribution
    'D': {'num_leaves': 127, 'min_child_samples': 50,  'learning_rate': 0.03, 'num_boost_round': 4000},
    'E': {'num_leaves': 255, 'min_child_samples': 80,  'learning_rate': 0.03, 'num_boost_round': 5000},  # high MAE
    'F': {'num_leaves': 127, 'min_child_samples': 50,  'learning_rate': 0.03, 'num_boost_round': 4000},
    'G': {'num_leaves': 63,  'min_child_samples': 50,  'learning_rate': 0.03, 'num_boost_round': 4000},  # most predictable
    'H': {'num_leaves': 127, 'min_child_samples': 30,  'learning_rate': 0.03, 'num_boost_round': 4000},  # fewer rows
    'I': {'num_leaves': 255, 'min_child_samples': 80,  'learning_rate': 0.03, 'num_boost_round': 5000},  # high MAE
    'J': {'num_leaves': 127, 'min_child_samples': 50,  'learning_rate': 0.03, 'num_boost_round': 4000},
    'K': {'num_leaves': 255, 'min_child_samples': 80,  'learning_rate': 0.03, 'num_boost_round': 5000},  # high MAE
}


def train_insurer_model(insurer_letter, train_df, feature_cols, n_folds=5):
    """Train LightGBM for one insurer with per-insurer hyperparams."""
    price_col = f"Insurer_{insurer_letter}_price"
    deductible_col = f"Insurer_{insurer_letter}_deductible"

    mask = train_df[price_col].notna()
    df_ins = train_df[mask]
    y = df_ins[price_col].to_numpy(dtype=np.float64, na_value=np.nan)

    # Features: common + this insurer's deductible + this insurer's TE cols
    ins_features = feature_cols.copy()
    if deductible_col in train_df.columns:
        ins_features.append(deductible_col)
    for te_col in te_cols_added.get(insurer_letter, []):
        if te_col in train_df.columns:
            ins_features.append(te_col)

    X = df_ins[ins_features].to_numpy(dtype=np.float64, na_value=np.nan)
    print(f"\n  Insurer {insurer_letter}: {len(df_ins)} rows, {len(ins_features)} features")

    ip = INSURER_PARAMS[insurer_letter]
    params = {
        'objective': 'regression_l1',
        'metric': 'mae',
        'boosting_type': 'gbdt',
        'num_leaves': ip['num_leaves'],
        'learning_rate': ip['learning_rate'],
        'feature_fraction': 0.7,
        'bagging_fraction': 0.7,
        'bagging_freq': 5,
        'min_child_samples': ip['min_child_samples'],
        'reg_alpha': 0.5,
        'reg_lambda': 0.5,
        'verbose': -1,
        'n_jobs': -1,
    }
    num_boost_round = ip['num_boost_round']

    models = []
    maes = []
    kf = KFold(n_splits=n_folds, shuffle=True, random_state=42)

    for fold, (train_idx, val_idx) in enumerate(kf.split(X)):
        X_tr, X_val = X[train_idx], X[val_idx]
        y_tr, y_val = y[train_idx], y[val_idx]

        dtrain = lgb.Dataset(X_tr, label=y_tr, feature_name=ins_features, free_raw_data=False)
        dval = lgb.Dataset(X_val, label=y_val, reference=dtrain, free_raw_data=False)

        model = lgb.train(
            params, dtrain, num_boost_round=num_boost_round, valid_sets=[dval],
            callbacks=[lgb.early_stopping(100), lgb.log_evaluation(0)]
        )

        preds = model.predict(X_val)
        mae = np.mean(np.abs(y_val - preds))
        maes.append(mae)
        models.append(model)
        print(f"    Fold {fold}: MAE={mae:.2f}, best_iter={model.best_iteration}")

    avg_mae = np.mean(maes)
    print(f"  CV MAE: {avg_mae:.2f}")
    return models, ins_features, avg_mae


print("\n" + "="*60)
print("TRAINING MODELS (v2 - per-insurer tuned)")
print("="*60)
t4 = time.time()

all_models = {}
all_features = {}
all_maes = {}

for ins in INSURERS:
    models, ins_features, mae = train_insurer_model(ins, train_fe, feature_cols)
    all_models[ins] = models
    all_features[ins] = ins_features
    all_maes[ins] = mae

print(f"\nTraining done in {time.time()-t4:.1f}s")

print("\n" + "="*60)
print("CV MAE SUMMARY (v2)")
print("="*60)
for ins in INSURERS:
    print(f"  Insurer {ins}: MAE = {all_maes[ins]:.2f}")

total_quoted = sum(train_fe[f"Insurer_{ins}_price"].notna().sum() for ins in INSURERS)
pooled_mae = sum(
    all_maes[ins] * train_fe[f"Insurer_{ins}_price"].notna().sum()
    for ins in INSURERS
) / total_quoted
print(f"\n  Pooled MAE: {pooled_mae:.2f}")


# ─── 5. Generate Predictions ────────────────────────────────────────────────
def predict_block(test_df, all_models, all_features):
    predictions = pd.DataFrame({'quote_id': test_df['quote_id']})
    for ins in INSURERS:
        ins_features = all_features[ins]
        X_test = test_df[ins_features].to_numpy(dtype=np.float64, na_value=np.nan)
        preds = np.mean([m.predict(X_test) for m in all_models[ins]], axis=0)
        preds = np.maximum(preds, 1.0)
        predictions[f"Insurer_{ins}_price"] = np.round(preds, 2)
    return predictions


print("\nGenerating predictions...")
preds2 = predict_block(test2_fe, all_models, all_features)
preds3 = predict_block(test3_fe, all_models, all_features)

# ─── 6. Save Submissions ────────────────────────────────────────────────────
out2 = SUBMISSIONS / "block2_submission.csv"
out3 = SUBMISSIONS / "block3_submission.csv"
preds2.to_csv(out2, sep=';', decimal='.', index=False)
preds3.to_csv(out3, sep=';', decimal='.', index=False)

print(f"\nSaved: {out2}")
print(f"Saved: {out3}")
print(f"Block2: {preds2.shape}, Block3: {preds3.shape}")
print(f"\nTotal time: {time.time()-t0:.1f}s")
print("Done!")
