"""风险指标计算模块"""
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
plt.rcParams['font.sans-serif'] = ['SimHei']
plt.rcParams['axes.unicode_minus'] = False
def calc_daily_returns(price_df):
    """计算日收益率
    
    Args:
        price_df: 收盘价 DataFrame (列名为股票代码/名称)
        
    Returns:
        DataFrame: 日收益率表格 (NaN 处理为 dropna)
    """
    return price_df.pct_change().dropna()


def calc_volatility(daily_returns, trading_days=252):
    """计算年化波动率
    
    Args:
        daily_returns: 日收益率 DataFrame
        trading_days: 年交易日天数
        
    Returns:
        Series: 各股票的年化波动率
    """
    return daily_returns.std() * np.sqrt(trading_days)


def calc_max_drawdown(accumulated_value):
    """计算最大回撤和回撤曲线
    
    Args:
        accumulated_value: 累计净值序列 (Series 或 DataFrame)
                          假设起始净值为 1，即实际价格/初始价格
        
    Returns:
        tuple: 
            - drawdown_min: 最大回撤值 (负数表示下跌比例)
            - drawdown_series: 每期回撤比例曲线
    """
     # 滚动最大值（expanding().max() 是到当前位置的历史最大值）
    rolling_max = accumulated_value.expanding().max()
    # 回撤比例 = (当前净值 / 历史最高) - 1
    drawdown = accumulated_value / rolling_max - 1
    # 返回最大回撤值和回撤序列
    return drawdown.min(), drawdown


def calc_sharpe_ratio(daily_returns, risk_free_rate=0.035, trading_days=252):
    """计算夏普比率 (Sharpe Ratio)
    
    公式：(R_p - R_f) / o_p
    其中 R_p 是投资组合平均收益，R_f 是无风险利率，o_p 是收益标准差
    
    Args:
        daily_returns: 日收益率 Series/DataFrame
        risk_free_rate: 年化无风险利率，默认 3.5% (中国国债收益率)
        trading_days: 年交易日天数，默认 252
        
    Returns:
        float/Series: 夏普比率（>1 较好，>1.5 优秀）
    """
    daily_rf = risk_free_rate / trading_days
    excess_returns = daily_returns - daily_rf
    sharpe = (excess_returns.mean() / excess_returns.std()) * np.sqrt(trading_days)
    return sharpe
    

def calc_var(daily_returns, confidence=0.95):
    """计算在险价值 (Value at Risk)
    
    VaR(95%) 含义：在正常市场条件下，我们有 95% 的把握认为
    单日损失不会超过这个值
    
    Args:
        daily_returns: 日收益率 Series/DataFrame
        confidence: 置信度，默认 95%(0.95)
        
    Returns:
        float/Series: 对应的损失阈值 (正数表示最大可能损失比例)
    """
    quantile = 1 - confidence  # 左侧尾部概率 (5%)
    var_values = daily_returns.quantile(quantile)
    
    # 返回正值表示"最多可能亏多少%"
    return var_values.abs()


def calc_skewness_kurtosis(daily_returns):
    """计算偏度和峰度"""
    from scipy import stats
    
    results = {}
    for stock in daily_returns.columns:
        col_data = daily_returns[stock]
        results[stock] = {
            '偏度': stats.skew(col_data),       
            '峰度': stats.kurtosis(col_data)   
        }
    
    return pd.DataFrame(results).T