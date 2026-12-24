from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from scipy.stats import weibull_min

ROOT = Path(__file__).resolve().parents[1]
DATA_FILE = ROOT / "data" / "simulated_lifetimes.csv"
FIG_DIR = ROOT / "figures"
FIG_DIR.mkdir(exist_ok=True)

df = pd.read_csv(DATA_FILE)
data = np.sort(df["lifetime_hours"].to_numpy())
n = len(data)

shape_hat, loc_hat, scale_hat = weibull_min.fit(data, floc=0)
b10_hat = weibull_min.ppf(0.10, c=shape_hat, loc=0, scale=scale_hat)

ecdf = np.arange(1, n + 1) / n
grid = np.linspace(0, data.max() * 1.05, 400)
fitted_cdf = weibull_min.cdf(grid, c=shape_hat, loc=0, scale=scale_hat)

plt.figure(figsize=(8, 6))
plt.step(data, ecdf, where="post", label="Observed ECDF")
plt.plot(grid, fitted_cdf, label="Fitted Weibull CDF")
plt.axhline(0.10, color="gray", linestyle="--", linewidth=1)
plt.axvline(b10_hat, color="gray", linestyle="--", linewidth=1)
plt.scatter([b10_hat], [0.10], color="red", zorder=5)
plt.annotate(
    f"B10 ≈ {b10_hat:.1f} h",
    xy=(b10_hat, 0.10),
    xytext=(b10_hat + 180, 0.18),
    arrowprops=dict(arrowstyle="->"),
)
plt.title("Observed ECDF vs fitted Weibull CDF")
plt.xlabel("Lifetime (hours)")
plt.ylabel("Cumulative failure probability")
plt.legend()
plt.grid(alpha=0.3)
plt.tight_layout()
plt.savefig(FIG_DIR / "ecdf_fit_check.png", dpi=150)
plt.show()