"""Verify integrity of the 42-run master_cross_degradation_summary.csv (v3.0.2, superseded by v4.0.0; see ERRATA.md)."""
from pathlib import Path
import pandas as pd

csv_path = Path(__file__).resolve().parent / "master_cross_degradation_summary.csv"

assert csv_path.exists(), "master_cross_degradation_summary.csv not found!"
df = pd.read_csv(csv_path)

print(f"Loaded: {csv_path} -> shape={df.shape}")
assert len(df) == 42, f"Expected 42 experimental runs (2 cohorts x 3 degradations x 7 models), got {len(df)}"
assert df.isna().sum().sum() == 0, f"Unexpected NaN values found:\n{df.isna().sum()}"

print("Columns:", list(df.columns))
print("\n[PASS] All 42 benchmark rows verified with zero missing values.")
