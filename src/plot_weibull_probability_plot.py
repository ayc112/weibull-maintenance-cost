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

# 绘图位置
p = (np.arange(1, n + 1) - 0.5) / n

x = np.log(data)
y = np.log(-np.log(1 - p))

# 用拟合参数生成理论直线：y = beta * ln(t) - beta * ln(eta)
xx = np.linspace(x.min(), x.max(), 200)
yy = shape_hat * xx - shape_hat * np.log(scale_hat)

plt.figure(figsize=(8, 6))
plt.scatter(x, y, label="Observed data", color="tab:blue")
plt.plot(xx, yy, color="tab:red", label="Fitted Weibull line")
plt.xlabel("ln(lifetime)")
plt.ylabel("ln(-ln(1 - p))")
plt.title("Weibull probability plot")
plt.legend()
plt.grid(alpha=0.3)
plt.tight_layout()
plt.savefig(FIG_DIR / "weibull_probability_plot.png", dpi=150)
plt.show()