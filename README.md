# Weibull 寿命分析与预防性维修成本优化

用模拟数据估计 Weibull 参数，比较“坏了才修”和“按固定间隔预防性更换”的长期成本率，找出成本最低的间隔。

- 计划：3 周
- 数据：模拟数据（Weibull shape=2, scale=1000 小时，n=50）
- 当前进度：已完成 Week 1 的模拟数据、参数估计和拟合检查
- 下一步：Week 2 成本模型与最优预防性维修间隔

## 项目问题

在给定模拟寿命数据和成本假设下，比较“坏了才修”与“按固定间隔预防性更换”的长期单位时间成本率，找出成本最低的预防性更换间隔。

- 输入：50 台设备的模拟寿命；预防性更换成本 Cp=200 元/次；故障维修成本 Cf=1000 元/次
- 输出：最优更换间隔 `t*`（小时）、对应的长期单位时间成本率，以及与“坏了才修”基线的对比
- 给谁用：设备维修负责人
- 评价指标：估计参数与真值参数 shape=2、scale=1000 小时之间的误差
- 详细定义：[docs/problem.md](docs/problem.md)
- 数据字典：[docs/data_dictionary.md](docs/data_dictionary.md)

## 数据与假设

- 模拟数据：Weibull(shape=2, scale=1000 小时)，样本量 n=50
- 字段：`unit_id`（设备编号，文本）、`lifetime_hours`（寿命，小时）
- 实际时间范围：265.40–1767.57 小时
- 每台设备寿命相互独立、同分布（i.i.d.）
- 全部设备观测到最终失效，无删失、无缺失
- 仅基于模拟情景，结果不能直接外推到真实设备

原始 CSV 保存在 `data/`，已被 `.gitignore` 忽略；可用固定随机种子 42 重新生成。

## Week 1 方法

1. 用固定随机种子 42 和 NumPy 生成 50 个 Weibull 寿命数据。
2. 用 `scipy.stats.weibull_min.fit(data, floc=0)` 做最大似然估计（MLE），只估计 shape 和 scale。
3. 用拟合参数计算平均寿命和 B10。
4. 用 ECDF 与拟合 CDF 对比、Weibull 概率图检查拟合效果。

## 当前结果

| 指标 | 拟合结果 | 真值参数下 | 样本结果 |
|---|---:|---:|---:|
| shape | 2.3215 | 2 | — |
| scale | 938.8808 小时 | 1000 小时 | — |
| 平均寿命 E[T] | 831.86 小时 | 886.23 小时 | 829.14 小时 |
| B10 | 356.14 小时 | 324.59 小时 | — |

- shape 相对误差：16.07%
- scale 相对误差：6.11%
- 估计值与真值不完全相同，是有限样本下的正常抽样波动；不能根据真值修改估计结果。

### 拟合检查

- ECDF 对比：从 B10 附近到约 750 小时，观测 ECDF 高于拟合 CDF；约 750 小时之后，观测 ECDF 低于拟合 CDF。
- Weibull 概率图：中间大部分点大致沿直线，左下尾部少数较早失效点落在直线下方。
- 结论：没有强证据直接否定 Weibull 假设，但拟合并不完美；样本量只有 50，这些偏差可能包含抽样波动。后续需继续检查，并在报告中说明局限性。

![寿命直方图](figures/lifetime_histogram.png)

![ECDF 与拟合 CDF](figures/ecdf_fit_check.png)

![Weibull 概率图](figures/weibull_probability_plot.png)

## 如何运行

环境：Python 3.10.7；依赖 `numpy`、`pandas`、`scipy`、`matplotlib`。

在项目根目录依次运行：

```powershell
python src/generate_data.py
python src/plot_histogram.py
python src/fit_weibull.py
python src/reliability_metrics.py
python src/plot_fit_check.py
python src/plot_weibull_probability_plot.py
```

## 项目结构

```text
weibull-maintenance-cost/
├── README.md
├── docs/                         # 问题定义、数据字典
├── src/                          # 模拟、拟合、可靠度指标、绘图脚本
├── figures/                      # 直方图、ECDF 检查图、Weibull 概率图
└── data/                         # 模拟 CSV（不提交）
```

## 局限性与下一步

- 数据是模拟的，不是真实设备观测；不能直接代表真实设备。
- 样本量 n=50，参数估计及 B10 存在抽样不确定性。
- 仅考虑完整失效数据，不处理删失。
- 拟合检查发现一定偏差，Weibull 假设并非完美。
- Week 2 将建立成本模型，计算基线成本率和最优预防性更换间隔，并做敏感性分析。

## 数据合规

本项目使用模拟数据，不包含个人隐私、公司或军工原始数据；仓库为 public。
