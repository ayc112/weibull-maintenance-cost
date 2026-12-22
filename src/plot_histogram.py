from pathlib import Path
import matplotlib.pyplot as plt
import pandas as pd
ROOT = Path(__file__).resolve().parents[1]
DATA_FILE = ROOT / "data" / "simulated_lifetimes.csv"
FIG_DIR = ROOT / "figures"
FIG_DIR.mkdir(exist_ok=True)

df = pd.read_csv(DATA_FILE)

plt.figure(figsize=(8, 5))
plt.hist(df["lifetime_hours"], bins=10, edgecolor="black")
plt.title("Simulated equipment lifetimes (n=50)")
plt.xlabel("Lifetime (hours)")
plt.ylabel("Count")
plt.grid(axis="y", alpha=0.3)
plt.tight_layout()

plt.savefig(FIG_DIR / "lifetime_histogram.png", dpi=150)
plt.show()