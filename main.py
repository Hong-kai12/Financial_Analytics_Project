"""
股票数据分析与风险评估项目 - 主程序入口 
输出:
    - terminal 打印风险指标结果
    - output/*.png → 可视化图表
"""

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


def print_separator(char='='):
    print(f"\n{char * 60}")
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
    
    # ==================== Step 2: 下载数据 ====================
    print(f"DEBUG: start_date = {start_date}")
    print(f"DEBUG: end_date = {end_date}")

    loader = StockDataLoader(start_date=start_date, end_date=end_date)
    
    try:
        df_price = loader.download_stock_data(stocks)
        
        if df_price.empty:
            print("\n❌ 错误：没有获取到任何股票数据！")
            return
        
        print('\n📊 数据加载成功:')
        print(df_price.head().to_string())
        
    except Exception as e:
        print(f"\n❌ 数据获取失败：{e}")
        return
    
    print_separator()
    
    # ==================== Step 3: 计算风险指标 ====================
    print("\n🧮 正在计算风险指标...")
    
    # 日收益率
    daily_returns = calc_daily_returns(df_price)
    
    # 年化波动率
    annual_volatility = calc_volatility(daily_returns)
    
    # 夏普比率 + 最大回撤
    sharpe_ratios = {}
    max_drawdowns = {}
    
    for stock in df_price.columns:
        sharpe_ratios[stock] = calc_sharpe_ratio(daily_returns[stock])
        cumulative_value = (1 + daily_returns[stock]).cumprod()
        max_dd, dd_series = calc_max_drawdown(cumulative_value)
        max_drawdowns[stock] = dd_series
    
    print_separator('=')
    print("📈 风险分析结果汇总")
    print_separator('=')
    
    for stock in df_price.columns:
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
    print_separator('*')
    
    # 清理资源
    loader.logout()


# 如果直接运行此文件则启动 main()
if __name__ == "__main__":
    main()