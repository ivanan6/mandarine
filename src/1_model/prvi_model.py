"""
Insurance Market Reverse Engineering — Hackathon Pipeline
=========================================================
Block 1 (train) → Feature Engineering → LightGBM per insurer → Predictions for Block 2 & 3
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
    """Apply all feature engineering steps."""
    df = df.copy()

    # --- Date columns → days since reference ---
    date_cols = ['contractor_birthdate', 'vehicle_first_registration_date',
                 'vehicle_country_first_registration_date', 'vehicle_last_registration_date',
                 'vehicle_inspection_report_date', 'vehicle_inspection_expiry_date']
    reference_date = pd.Timestamp('2025-01-01')

    for col in date_cols:
        if col not in df.columns:
            continue
        parsed = pd.to_datetime(df[col], format='%d/%m/%Y', errors='coerce')
        if parsed.notna().sum() < len(df) * 0.2:
            parsed = pd.to_datetime(df[col], errors='coerce')
        df[col + '_days'] = (reference_date - parsed).dt.days
        df.drop(columns=[col], inplace=True)

    # --- Convert remaining string columns to numeric ---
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

    # --- Driver age ---
    if 'contractor_birthdate_days' in df.columns:
        df['driver_age'] = df['contractor_birthdate_days'] / 365.25
        df['young_driver'] = (df['driver_age'] < 25).astype(float)
        df['senior_driver'] = (df['driver_age'] > 65).astype(float)

    # --- Claim-free years risk bucket ---
    if 'claim_free_years' in df.columns:
        cfy = pd.to_numeric(df['claim_free_years'], errors='coerce')
        df['claim_free_years'] = cfy
        df['claim_risk_bucket'] = np.where(cfy < 0, 0,
                                  np.where(cfy <= 3, 1,
                                  np.where(cfy <= 10, 2, 3)))

    # --- Vehicle derived features ---
    vp = df.get('vehicle_power')
    vnw = df.get('vehicle_net_weight')
    if vp is not None and vnw is not None:
        df['power_to_weight'] = pd.to_numeric(vp, errors='coerce') / pd.to_numeric(vnw, errors='coerce').replace(0, np.nan)

    vvn = df.get('vehicle_value_new')
    va = df.get('vehicle_age')
    if vvn is not None and va is not None:
        df['value_per_age'] = pd.to_numeric(vvn, errors='coerce') / (pd.to_numeric(va, errors='coerce') + 1)

    ves = df.get('vehicle_engine_size')
    vnc = df.get('vehicle_number_of_cylinders')
    if ves is not None and vnc is not None:
        df['displacement_per_cylinder'] = pd.to_numeric(ves, errors='coerce') / pd.to_numeric(vnc, errors='coerce').replace(0, np.nan)

    vl = df.get('vehicle_length')
    vw = df.get('vehicle_width')
    if vl is not None and vw is not None:
        df['vehicle_area'] = pd.to_numeric(vl, errors='coerce') * pd.to_numeric(vw, errors='coerce')

    # --- Location risk proxy ---
    mc = df.get('municipality_crimes_per_1000')
    if mc is not None and vvn is not None:
        df['theft_risk_proxy'] = pd.to_numeric(mc, errors='coerce') * pd.to_numeric(vvn, errors='coerce') / 1000

    # --- Coverage ordinal ---
    if 'coverage' in df.columns:
        df['coverage_ordinal'] = df['coverage'].map({'mtpl': 0, 'limited_casco': 1, 'casco': 2})

    # --- Boolean columns to int ---
    bool_cols = ['is_driver_owner', 'vehicle_is_imported',
                 'vehicle_is_imported_within_last_12_months',
                 'vehicle_can_be_registered', 'vehicle_has_open_recall',
                 'vehicle_is_marked_for_export', 'vehicle_is_taxi']
    bool_map = {'True': 1, 'False': 0, 'true': 1, 'false': 0,
                True: 1, False: 0, '1': 1, '0': 0, 'yes': 1, 'no': 0}
    for col in bool_cols:
        if col in df.columns:
            df[col] = df[col].map(bool_map)

    # --- Payment frequency ordinal ---
    if 'payment_frequency' in df.columns:
        df['payment_freq_ordinal'] = df['payment_frequency'].map(
            {'yearly': 0, 'half_yearly': 1, 'quarterly': 2, 'monthly': 3})

    # --- Frequency encoding for high-cardinality categoricals ---
    freq_encode_cols = ['vehicle_maker', 'vehicle_model', 'postal_code',
                        'province', 'municipality', 'vehicle_fuel_type',
                        'vehicle_primary_color', 'vehicle_odometer_verdict_code',
                        'postal_code_urban_category']
    for col in freq_encode_cols:
        if col in df.columns:
            freq = df[col].value_counts(normalize=True)
            df[col + '_freq'] = df[col].map(freq).astype(float)

    # --- Drop unhelpful columns ---
    drop_cols = ['vehicle_number_plate', 'usage',
                 'second_driver_birthdate', 'second_driver_claim_free_years',
                 'postal_code_houses_owned_by_rental_association_ratio',
                 'vehicle_ownership_duration',
                 'payment_frequency', 'coverage']
    drop_cols.extend(freq_encode_cols)  # drop originals, keep _freq versions

    existing_drops = [c for c in drop_cols if c in df.columns]
    df.drop(columns=existing_drops, inplace=True)

    # --- Ensure all remaining columns are numeric ---
    for col in df.columns:
        if col.startswith('Insurer_') or col == 'quote_id':
            continue
        if not pd.api.types.is_numeric_dtype(df[col]):
            df[col] = pd.to_numeric(df[col], errors='coerce')

    return df


print("\nEngineering features...")
t2 = time.time()
train_fe = engineer_features(train)
print(f"  Train FE done in {time.time()-t2:.1f}s")
t3 = time.time()
test2_fe = engineer_features(test2)
test3_fe = engineer_features(test3)
print(f"  Test FE done in {time.time()-t3:.1f}s")

# ─── 3. Prepare feature matrix ──────────────────────────────────────────────
non_feature_cols = PRICE_COLS + ['quote_id']
feature_cols = [c for c in train_fe.columns if c not in non_feature_cols and c not in DEDUCTIBLE_COLS]

print(f"\nFeature columns: {len(feature_cols)}")
print(f"First 20: {feature_cols[:20]}")


# ─── 4. Train LightGBM per insurer ──────────────────────────────────────────
def train_insurer_model(insurer_letter, train_df, feature_cols, n_folds=5):
    """Train a LightGBM model for one insurer."""
    price_col = f"Insurer_{insurer_letter}_price"
    deductible_col = f"Insurer_{insurer_letter}_deductible"

    mask = train_df[price_col].notna()
    df_ins = train_df[mask]
    y = df_ins[price_col].to_numpy(dtype=np.float64, na_value=np.nan)

    ins_features = feature_cols.copy()
    if deductible_col in train_df.columns:
        ins_features.append(deductible_col)

    X = df_ins[ins_features].to_numpy(dtype=np.float64, na_value=np.nan)
    print(f"\n  Insurer {insurer_letter}: {len(df_ins)} rows, {len(ins_features)} features")

    params = {
        'objective': 'regression_l1',
        'metric': 'mae',
        'boosting_type': 'gbdt',
        'num_leaves': 127,
        'learning_rate': 0.05,
        'feature_fraction': 0.8,
        'bagging_fraction': 0.8,
        'bagging_freq': 5,
        'min_child_samples': 50,
        'reg_alpha': 0.1,
        'reg_lambda': 0.1,
        'verbose': -1,
        'n_jobs': -1,
    }

    models = []
    maes = []
    kf = KFold(n_splits=n_folds, shuffle=True, random_state=42)

    for fold, (train_idx, val_idx) in enumerate(kf.split(X)):
        X_tr, X_val = X[train_idx], X[val_idx]
        y_tr, y_val = y[train_idx], y[val_idx]

        dtrain = lgb.Dataset(X_tr, label=y_tr, feature_name=ins_features, free_raw_data=False)
        dval = lgb.Dataset(X_val, label=y_val, reference=dtrain, free_raw_data=False)

        model = lgb.train(
            params, dtrain, num_boost_round=2000, valid_sets=[dval],
            callbacks=[lgb.early_stopping(50), lgb.log_evaluation(0)]
        )

        preds = model.predict(X_val)
        mae = np.mean(np.abs(y_val - preds))
        maes.append(mae)
        models.append(model)

    avg_mae = np.mean(maes)
    print(f"  CV MAE: {avg_mae:.2f} (folds: {[f'{m:.2f}' for m in maes]})")
    return models, ins_features, avg_mae


print("\n" + "="*60)
print("TRAINING MODELS")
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
print("CV MAE SUMMARY")
print("="*60)
for ins in INSURERS:
    print(f"  Insurer {ins}: MAE = {all_maes[ins]:.2f}")

total_quoted = sum(train_fe[f"Insurer_{ins}_price"].notna().sum() for ins in INSURERS)
weighted_mae = sum(
    all_maes[ins] * train_fe[f"Insurer_{ins}_price"].notna().sum()
    for ins in INSURERS
) / total_quoted
print(f"\n  Pooled MAE (weighted): {weighted_mae:.2f}")


# ─── 5. Generate Predictions ────────────────────────────────────────────────
def predict_block(test_df, all_models, all_features):
    predictions = pd.DataFrame({'quote_id': test_df['quote_id']})
    for ins in INSURERS:
        ins_features = all_features[ins]
        X_test = test_df[ins_features].to_numpy(dtype=np.float64, na_value=np.nan)
        preds = np.mean([m.predict(X_test) for m in all_models[ins]], axis=0)
        preds = np.maximum(preds, 1.0)
        predictions[f"Insurer_{ins}_price"] = preds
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
