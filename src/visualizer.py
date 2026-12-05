"""可视化模块 - 使用 Matplotlib 生成交互式图表

说明：
- 本模块只负责"画"，所有"算"的工作都由 risk_metrics.py 完成
- 函数接收的输入全是数据，不是股票名或原始价格
"""
import matplotlib.pyplot as plt
plt.rcParams['font.sans-serif'] = ['SimHei']  
plt.rcParams['axes.unicode_minus'] = False
import numpy as np
def plot_cumulative_returns(daily_returns, save_path='output/cumulative_returns.png'):
    """
    绘制累计收益率对比折线图
    
    Args:
        daily_returns: 日收益率 DataFrame (来自 risk_metrics.calc_daily_returns)
        save_path: 输出文件路径
        
    Returns:
        None
    """
    fig, ax = plt.subplots(figsize=(12, 6))
    
    # 遍历每只股票，画累计曲线
    for column in daily_returns.columns:
        cumulative_curve = (1 + daily_returns[column]).cumprod()
        
        ax.plot(
            cumulative_curve.index, 
            cumulative_curve.values, 
            linewidth=2, 
            label=column
        )
    
    # 设置标题和标签
    ax.set_title('📈 三大龙头股票累计收益率对比', fontsize=14, fontweight='bold')
    ax.set_xlabel('日期', fontsize=10)
    ax.set_ylabel('累计净值', fontsize=10)
    
    # 添加网格 + 图例
    ax.grid(True, alpha=0.3, linestyle='--')
    ax.legend(loc='best', framealpha=0.9)
    
    # 保存图片并打印信息
    plt.tight_layout()
    plt.savefig(save_path, dpi=300, bbox_inches='tight')
    print(f"✅ 累计收益率图已保存为 {save_path}")


def plot_volatility_comparison(annual_volatility, save_path='output/volatility_comparison.png'):
    """
    绘制年化波动率对比柱状图
    
    Args:
        annual_volatility: Series (索引: 股票名，值: 年化波动率)
                          来自 risk_metrics.calc_volatility
        save_path: 输出文件路径
        
    Returns:
        None
    """
    fig, ax = plt.subplots(figsize=(8, 5))
    
    # 准备数据
    stocks = annual_volatility.index.tolist()
    values = annual_volatility.values * 100  # 转成百分比
    
    # 颜色映射
    colors = ['#e74c3c', '#f39c12', '#3498db'][:len(stocks)]
    
    # 画柱状图
    bars = ax.bar(stocks, values, color=colors, edgecolor='gray', linewidth=1.2)
    
    # 在柱子上方标注数值
    for bar, val in zip(bars, values):
        ax.text(
            bar.get_x() + bar.get_width() / 2, 
            bar.get_height() + 1,  # 上面一点的位置
            f'{val:.2f}%', 
            ha='center', 
            fontsize=10
        )
    
    # 设置标题和标签
    ax.set_title('📊 年化波动率对比 (%)', fontsize=14, fontweight='bold')
    ax.set_ylabel('波动率 (%)', fontsize=10)
    
    # 添加平均值参考线
    avg_val = values.mean()
    ax.axhline(y=avg_val, linestyle='--', color='gray', 
               label=f'平均 ({avg_val:.2f}%)')
    ax.legend(framealpha=0.9)
    ax.grid(True, alpha=0.3, axis='y')
    
    # 保存图片并打印信息
    plt.tight_layout()
    plt.savefig(save_path, dpi=300, bbox_inches='tight')
    print(f"✅ 波动率柱状图已保存为 {save_path}")


def plot_max_drawdown(drawdown_dict, save_path='output/max_drawdown.png'):
    """
    绘制最大回撤曲线对比图
    
    Args:
        drawdown_dict: dict, {{股票名: 回撤序列}}
                      回撤序列来自 risk_metrics.calc_max_drawdown
        save_path: 输出文件路径
        
    Returns:
        None
    """
    fig, ax = plt.subplots(figsize=(12, 6))
    
    # 绘制回撤曲线 (负数表示亏损)
    for stock, dd_series in drawdown_dict.items():
        ax.plot(
            dd_series.index, 
            dd_series.values, 
            label=stock, 
            linewidth=1.5,
            alpha=0.9
        )
    
    # 标记最大回撤点
    for stock, dd_series in drawdown_dict.items():
        min_idx = dd_series.idxmin()
        min_val = dd_series.min()
        ax.annotate(
            f'{stock}\n{min_val*100:.2f}%',
            xy=(min_idx, min_val),
            xytext=(5, 5),
            textcoords='offset points',
            bbox=dict(boxstyle='round,pad=0.3', facecolor='lightcoral'),
            arrowprops=dict(arrowstyle='->', color='black'),
            fontsize=9
        )
    
    # 设置标题和标签
    ax.set_title('📉 最大回撤时序对比 (越往下风险越高)', 
                 fontsize=14, fontweight='bold')
    ax.set_xlabel('日期', fontsize=10)
    ax.set_ylabel('回撤比例 (%)', fontsize=10)
    
    # 添加网格和图例
    ax.grid(True, alpha=0.3, linestyle='--')
    ax.legend(loc='best', framealpha=0.9)
    
    # 保存图片并打印信息
    plt.tight_layout()
    plt.savefig(save_path, dpi=300, bbox_inches='tight')
    print(f"✅ 最大回撤图已保存为 {save_path}")


def create_summary_dashboard(df_price, daily_returns, annual_volatility, 
                             max_drawdowns, sharpe_ratios, 
                             save_path='output/summary_dashboard.png'):
    """
    生成综合摘要图表 (单页展示所有关键指标)
    
    Args:
        df_price: 原始价格 DataFrame
        daily_returns: 日收益率 DataFrame
        annual_volatility: 年化波动率 Series
        max_drawdowns: 各股最大回撤 dict
        sharpe_ratios: 各股夏普比率 dict
        save_path: 输出路径
        
    Returns:
        None
    """
    fig, axes = plt.subplots(2, 2, figsize=(14, 10))
    
    # ===== 左上：累计收益率 =====
    for column in df_price.columns:
        cum_ret = (1 + daily_returns[column]).cumprod()
        axes[0, 0].plot(cum_ret.index, cum_ret.values, label=column, linewidth=2)
    axes[0, 0].set_title('累计收益率', fontweight='bold')
    axes[0, 0].legend(loc='best')
    axes[0, 0].grid(True, alpha=0.3)
    
    # ===== 右上：波动率柱状图 =====
    bars = axes[0, 1].bar(annual_volatility.index, 
                          annual_volatility.values * 100, 
                          color=['#e74c3c', '#f39c12', '#3498db'])
    for bar, val in zip(bars, annual_volatility.values * 100):
        axes[0, 1].text(bar.get_x() + bar.get_width()/2, bar.get_height()+1, 
                       f'{val:.2f}%', ha='center')
    axes[0, 1].set_title('年化波动率 (%)', fontweight='bold')
    axes[0, 1].set_ylabel('波动率 (%)')
    axes[0, 1].grid(True, alpha=0.3, axis='y')
    
    # ===== 左下：最大回撤 =====
    for stock, dd in max_drawdowns.items():
        axes[1, 0].plot(dd.index, dd.values, label=stock)
        min_idx, min_val = dd.idxmin(), dd.min()
        axes[1, 0].annotate(f'{min_val*100:.1f}%', xy=(min_idx, min_val), 
                           xytext=(5, 5), textcoords='offset points')
    axes[1, 0].set_title('最大回撤 (%)', fontweight='bold')
    axes[1, 0].legend(loc='best')
    axes[1, 0].grid(True, alpha=0.3)
    
    # ===== 右下：夏普比率表格 =====
    table_data = [[stock, f'{sharpe_ratios[stock]:.3f}'] 
                  for stock in df_price.columns]
    
    table = axes[1, 1].table(
        cellText=table_data,
        colLabels=['股票', '夏普比率'],
        loc='center',
        cellLoc='center'
    )
    table.auto_set_font_size(False)
    table.scale(1.2, 1.5)
    axes[1, 1].axis('off')
    axes[1, 1].set_title('夏普比率 (越大越好)', fontweight='bold')
    
    plt.suptitle('🎯 股票风险分析摘要', fontsize=16, fontweight='bold', y=1.02)
    plt.tight_layout()
    plt.savefig(save_path, dpi=300, bbox_inches='tight')
    print(f"✅ 综合摘要图已保存为 {save_path}")