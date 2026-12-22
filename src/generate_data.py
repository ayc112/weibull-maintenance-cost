#固定随机种子
#生成weibull分布的数据，n=50，scale=1000小时，Weibull shape=2
#生成50个设备编号，从M1001开始
#保存成CSV文件
#查看前三行
from pathlib import Path
import numpy as np
import pandas as pd
ROOT = Path(__file__).resolve().parents[1]
DATA_DIR = ROOT / "data"
DATA_DIR.mkdir(exist_ok=True)
rng = np.random.default_rng(42)
n = 50
shape = 2
scale = 1000.0
lifetimes = rng.weibull(shape, size=n) * scale
unit_ids = [f"M{1001 + i}" for i in range(n)]
df = pd.DataFrame({
    "unit_id": unit_ids,
    "lifetime_hours": lifetimes,
})
df.to_csv(DATA_DIR / "simulated_lifetimes.csv", index=False)
print(df.head(3))