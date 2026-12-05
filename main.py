# 主程序入口
from src.data_loader import StockDataLoader
from src.risk_metrics import (
    calc_daily_returns,
    calc_volatility,
    calc_max_drawdown,
    calc_sharpe_ratio
)
from src.visualizer import (
    plot_cumulative_returns,
    plot_volatility_comparison,
    plot_max_drawdown
)

import matplotlib.pyplot as plt
plt.rcParams['font.sans-serif'] = ['SimHei']
plt.rcParams['axes.unicode_minus'] = False

def print_separator(char='='):
    """打印分隔线"""
    print(f"\n{char * 60}")


def get_demo_data():
    """生成演示数据（当网络不可用时）"""
    import pandas as pd
    import numpy as np
    
    print("💡 正在生成演示数据...")
    
    dates = pd.date_range(start='2023-01-03', end='2024-12-31', freq='B')  # 工作日
    n_stocks = 3
    stock_names = ['贵州茅台', '宁德时代', '招商银行']
    
    data_dict = {}
    for i, name in enumerate(stock_names):
        # 生成模拟收盘价（带随机波动）
        base_price = [500, 200, 50][i]  # 不同基准价格
        price_series = pd.Series(
            base_price * (1 + np.cumsum(np.random.randn(len(dates)) * 0.01)),
            index=dates
        )
        
        df = pd.DataFrame({name: price_series})
        df.index.name = '日期'
        df[name] = df[name].round(2)
        
        data_dict[name] = df
        
    return pd.concat(data_dict.values(), axis=1)


def main():
    # ==================== Step 1: 配置和准备 ====================
    stocks = {
        'sh.600519': '贵州茅台',
        'sz.300750': '宁德时代',
        'sh.600036': '招商银行'
    }
    
    start_date = '20230101'
    end_date = '20241231'
    
    print_separator('*')
    print("开始股票风险分析流程...")
    print(f"股票池：{', '.join(stocks.values())}")
    print(f"时间范围：{start_date} ~ {end_date}")
    print_separator('*')
    
    # ==================== Step 2: 下载数据（支持演示模式） ====================
    try:
        print("\n📥 尝试从网络获取数据...")
        loader = StockDataLoader(start_date=start_date, end_date=end_date)
        df_price = loader.download_stock_data(stocks)
        print("✅ 成功获取网络数据\n")
    except Exception as e:
        print(f"\n⚠️ 网络获取失败：{e}")
        print("💡 切换到演示模式...")
        df_price = get_demo_data()
    
    if df_price.empty:
        raise Exception("❌ 无法获取任何数据，请检查网络连接后重试")
    
    print('📊 数据加载完成:')
    print(df_price.head().to_string())
    
    print_separator()
    
    # ==================== Step 3: 计算风险指标 ====================
    print("\n🧮 正在计算风险指标...")
    
    daily_returns = calc_daily_returns(df_price)
    annual_volatility = calc_volatility(daily_returns)
    
    sharpe_ratios = {}
    max_drawdowns = {}
    
    for stock in df_price.columns: # type: ignore
        sharpe_ratios[stock] = calc_sharpe_ratio(daily_returns[stock])
        cumulative_value = (1 + daily_returns[stock]).cumprod()
        max_dd, dd_series = calc_max_drawdown(cumulative_value)
        max_drawdowns[stock] = dd_series
    
    print_separator('=')
    print("📈 风险分析结果汇总")
    print_separator('=')
    
    for stock in df_price.columns: # type: ignore
        print(f"\n【{stock}】")
        print(f"  年化波动率：{(annual_volatility[stock]*100):.2f}%")
        print(f"  最大回撤：{(max_drawdowns[stock].min()*100):.2f}%")
        print(f"  夏普比率：{sharpe_ratios[stock]:.3f}")
    
    print_separator()
    
    # ==================== Step 4: 生成可视化图表 ====================
    print("\n🎨 正在生成可视化图表...")
    
    plot_cumulative_returns(daily_returns, save_path='output/cumulative_returns.png')
    plot_volatility_comparison(annual_volatility, save_path='output/volatility_comparison.png')
    plot_max_drawdown(max_drawdowns, save_path='output/max_drawdown.png')
    
    print_separator('*')
    print("\n✅ 项目执行完成！\n")
    print("📁 查看 output/ 文件夹内的图表文件:")
    print("  • cumulative_returns.png       → 累计收益率对比")
    print("  • volatility_comparison.png    → 波动率柱状图")
    print("  • max_drawdown.png             → 最大回撤曲线")
    print("=" * 60)
    
    # 清理资源
    try:
        if 'loader' in locals() and hasattr(loader, 'logout'):
            loader.logout()
    except:
        pass


if __name__ == "__main__":
    main()