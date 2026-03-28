"""
Ensemble: Average LightGBM (v3) + CatBoost predictions
"""
import pandas as pd
from pathlib import Path

SUBMISSIONS = Path(__file__).resolve().parent.parent / "submissions"

# Load predictions from both models
lgb2 = pd.read_csv(SUBMISSIONS / "block2_v3.csv", sep=';')
lgb3 = pd.read_csv(SUBMISSIONS / "block3_v3.csv", sep=';')
cb2 = pd.read_csv(SUBMISSIONS / "block2_catboost.csv", sep=';')
cb3 = pd.read_csv(SUBMISSIONS / "block3_catboost.csv", sep=';')

# Average (equal weight)
price_cols = [c for c in lgb2.columns if c != 'quote_id']

ens2 = lgb2[['quote_id']].copy()
ens3 = lgb3[['quote_id']].copy()

for col in price_cols:
    ens2[col] = ((lgb2[col] + cb2[col]) / 2).round(2)
    ens3[col] = ((lgb3[col] + cb3[col]) / 2).round(2)

ens2.to_csv(SUBMISSIONS / "block2_ensemble.csv", sep=';', decimal='.', index=False)
ens3.to_csv(SUBMISSIONS / "block3_ensemble.csv", sep=';', decimal='.', index=False)

print("Ensemble saved!")
print(f"  block2_ensemble.csv: {ens2.shape}")
print(f"  block3_ensemble.csv: {ens3.shape}")
