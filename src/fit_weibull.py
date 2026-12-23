from pathlib import Path

import pandas as pd
from scipy.stats import weibull_min

ROOT = Path(__file__).resolve().parents[1]
DATA_FILE = ROOT / "data" / "simulated_lifetimes.csv"

df = pd.read_csv(DATA_FILE)
data = df["lifetime_hours"].to_numpy()

# floc=0：把位置参数固定为 0，只估计 shape 和 scale
shape_hat, loc_hat, scale_hat = weibull_min.fit(data, floc=0)

print(f"Estimated shape = {shape_hat:.4f}")
print(f"Estimated scale = {scale_hat:.4f} hours")
print(f"Estimated location = {loc_hat}")

true_shape = 2
true_scale = 1000

print(f"Shape relative error = {abs(shape_hat - true_shape) / true_shape:.2%}")
print(f"Scale relative error = {abs(scale_hat - true_scale) / true_scale:.2%}")