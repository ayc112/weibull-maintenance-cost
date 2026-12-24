from pathlib import Path

import pandas as pd
from scipy.stats import weibull_min

ROOT = Path(__file__).resolve().parents[1]
DATA_FILE = ROOT / "data" / "simulated_lifetimes.csv"

df = pd.read_csv(DATA_FILE)
data = df["lifetime_hours"].to_numpy()

shape_hat, loc_hat, scale_hat = weibull_min.fit(data, floc=0)

mean_hat = weibull_min.mean(c=shape_hat, loc=0, scale=scale_hat)
b10_hat = weibull_min.ppf(0.10, c=shape_hat, loc=0, scale=scale_hat)

true_mean = weibull_min.mean(c=2, loc=0, scale=1000)
true_b10 = weibull_min.ppf(0.10, c=2, loc=0, scale=1000)

print(f"Estimated shape = {shape_hat:.4f}")
print(f"Estimated scale = {scale_hat:.4f} hours")
print(f"Estimated mean lifetime = {mean_hat:.2f} hours")
print(f"Estimated B10 = {b10_hat:.2f} hours")
print(f"Sample mean = {data.mean():.2f} hours")
print(f"True-parameter mean = {true_mean:.2f} hours")
print(f"True-parameter B10 = {true_b10:.2f} hours")