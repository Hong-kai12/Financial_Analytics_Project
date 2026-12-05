![Tests](https://img.shields.io/badge/tests-4_passed-blue?style=for-the-badge&logo=pytest)
![Python](https://img.shields.io/badge/python-3.11+-blue.svg?style=for-the-badge)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg?style=for-the-badge)](LICENSE)
# 📈 股票数据分析与风险评估系统

## 🎯 项目简介

这是一个面向量化分析初学者的实战级 Python 项目，展示了从
**数据获取 → 风险计算 → 可视化展示**的全流程。

### 适用人群

- ✅ 大学生自学 Python 金融数据分析
- ✅ 想做一个可展示的编程作品
- ✅ 想理解如何组织一个标准 Python 项目

---

## 🚀 快速开始

### 安装依赖
"请先确保已安装 Python 3.11+，可以通过 python --version 检查"

```bash
pip install -r requirements.txt
运行主程序
Bash
Enable word wrap
Copy code
python main.py
查看输出
生成的图表保存在 output/ 文件夹中：
• cumulative_returns.png → 累计收益率对比图
• volatility_comparison.png → 年化波动率柱状图
• max_drawdown.png → 最大回撤时序图
￼
🏗️ 项目架构
Enable word wrap
Copy code
Financial_Analytics_Project/
├── src/                      # 核心业务逻辑模块
│   ├── data_loader.py        # 数据获取封装（支持错误处理）
│   ├── risk_metrics.py       # 风险指标计算函数库
│   └── visualizer.py         # Matplotlib 专业可视化
├── tests/                    # pytest 自动化测试
│   └── test_risk_metrics.py  # 单元测试覆盖核心算法
├── notebooks/                # Jupyter Notebook 实验记录
│   └── analysis_v1.ipynb     # 初始版分析脚本
├── output/                   # 生成的可视化成果
├── data/                     # 数据缓存目录（可选）
├── main.py                   # 程序入口文件
├── requirements.txt          # 依赖清单
├── .gitignore                # Git 版本控制配置
└── README.md                 # 本文档
￼
📊 核心功能
功能模块
说明
技术亮点
数据加载
自动下载 A 股历史行情数据
✓ 支持多股票批量查询
✓ 内置错误处理和重试机制
风险分析
波动率/最大回撤/夏普比率计算
✓ 每个函数独立测试验证
✓ 符合金融学标准公式
可视化
Matplotlib 生成专业统计图
✓ 坐标轴标注/网格线/平均值参考线
✓ 柱状图顶部数值显示
测试体系
pytest 自动化测试框架
✓ 4 个测试用例覆盖核心算法
✓ 浮点数精度误差处理
Copy table
Expand table
￼
🧪 测试覆盖
运行测试命令：
Bash
Enable word wrap
Copy code
pytest tests/ -v
当前测试结果：4 passed in 0.4s
所有核心计算函数都通过了单元测试验证，确保代码质量可靠！✅
￼
⚠️ 重要说明
关于数据源 (baostock)
本项目的默认数据源是 baostock，如果遇到以下报错：
Plain text
Enable word wrap
Copy code
❌ 日期格式不正确，请修改。
❌ 数据获取失败：'NoneType' object has no attribute 'error_code'
解决方案：
1. 检查是否开启了网络加速器（需要关闭）
2. baostock 服务器可能临时维护，等待几小时再试
3. 或切换到更稳定的 Tushare Pro（需注册账号）
Python 版本兼容性
推荐使用 Python 3.11.x 或 3.12.x LTS，因为本项目在 3.14+ 版本遇到过兼容性问题。
￼
## 🖥️ 跨平台兼容性说明

### Windows 用户
- ✅ **无需额外配置**，自动支持中文字体显示

### macOS 用户
本项目的 Matplotlib 可视化模块默认使用 SimHei（黑体），但 macOS 系统没有该字体。

#### 解决方案：修改代码中的字体（推荐）

在项目根目录打开 `src/visualizer.py`，找到文件头部这行代码：

```python
plt.rcParams['font.sans-serif'] = ['SimHei']  # ← macOS 上需要改
# 选项 A: 苹方（PingFang SC）- 推荐使用
plt.rcParams['font.sans-serif'] = ['PingFang SC']

# 选项 B: STHeiti（华文黑体）
plt.rcParams['font.sans-serif'] = ['STHeiti']

### LINUX 用户
本项目的 Matplotlib 可视化模块默认使用 SimHei（黑体），但 LINUX 系统没有该字体。

#### 解决方案：修改代码中的字体（推荐）

在项目根目录打开 `src/visualizer.py`，找到文件头部这行代码：

```python
plt.rcParams['font.sans-serif'] = ['WenQuanYi Micro Hei']

## 💡 业务洞察与投资建议

### 核心发现

通过对贵州茅台、宁德时代、招商银行三家龙头企业 **2023-2024年** 的数据分析，得出以下关键结论：

#### 1️⃣ 收益表现差异显著

| 股票 | 累计收益率趋势 | 风险特征 |
|------|---------------|----------|
| **贵州茅台** | 🟢 稳步上涨，长期表现最佳 | 低波动 (13.31%)，最大回撤仅 -13.76%，防御属性强 |
| **宁德时代** | 🟡 中期调整明显，后期复苏 | 中等波动 (16.64%)，最大回撤 -29.54%，成长性强但风险较高 |
| **招商银行** | 🔴 持续下行，表现最差 | 高波动 (24.28%)，最大回撤高达 -57.75%，周期性风险显著 |

> 📊 **可视化预览：**
> ![累计收益率对比](assets/screenshots/cumulative_returns.png)  
> 图示：三条曲线明显分化，贵州茅台展现最强韧性，招商银行受银行板块周期影响最深

---

#### 2️⃣ 风险控制角度分析

```text
最大回撤排序（从高到低）：
├─ 招商银行 (-57.75%) → 极端风险警示
├─ 宁德时代 (-29.54%) → 成长性伴随波动
└─ 贵州茅台 (-13.76%) → 防御首选资产

投资启示：
- 保守型投资者可优先配置贵州茅台（低回撤 + 稳定收益）
- 激进型投资者需谨慎选择宁德时代（高收益伴随高波动）
- 招商银行需警惕行业周期性风险（当前银行业处于下行周期）

#### 3️⃣ 资产配置建议
基于风险分散理论，构建组合时注意：
组合类型	  推荐配置比例	                        原因说明
稳健型	  茅台 60% + 招行 20% + 宁德 20%	        控制整体回撤在可控范围
均衡型	  茅台 40% + 宁德时代 30% + 招行 30%	平衡收益与波动
进取型	  宁德时代 50% + 茅台 30% + 招行 20%	追求更高收益，承担相应风险

#### 4️⃣ 行业启示
- 消费股（茅台）：在经济不确定性中仍展现强大抗风险能力
- 新能源（宁德）：受政策和技术迭代影响较大，适合波段操作
- 金融股（招行）：周期敏感度高，需密切关注宏观经济指标


💡 扩展建议
如需进一步分析，可扩展以下功能：
-  添加双均线策略回测模块
-  支持更多技术指标（Beta、Alpha、Sharpe Ratio 等）
-  PDF 报告自动生成（含图表和分析结论）
-  Streamlit Web 界面实现交互式展示

￼
🛠️ 技术栈
类别
工具/库
用途
编程语言
Python 3.11+
核心开发语言
数据处理
Pandas / NumPy
DataFrame 操作 + 数学运算
数据接口
baostock 
免费 A 股历史行情
可视化
Matplotlib
专业统计图表绘制
单元测试
pytest
自动化测试框架
Copy table
Expand table
￼
📄 License
MIT License — 开源自用均可，欢迎交流和复用！
￼
👨‍💻 作者
• 大一学生自学项目
• 欢迎在 GitHub提 Issue或在群里讨论！
