"""风险指标计算模块的单元测试"""
import pytest # type: ignore
import pandas as pd
import numpy as np
from src.risk_metrics import (
    calc_daily_returns,
    calc_volatility,
    calc_max_drawdown,
    calc_sharpe_ratio
)


def test_calc_daily_returns():
    """测试日收益率计算"""
    # 模拟价格数据
    prices = pd.DataFrame({
        'stock1': [100, 105, 103],
        'stock2': [50, 52, 51]
    })
    
    returns = calc_daily_returns(prices)
    
    assert isinstance(returns, pd.DataFrame), "返回类型必须是 DataFrame"
    assert len(returns) == 2, f"应该有 2 行数据（第一行 NaN 被删除），实际 {len(returns)}"


def test_calc_volatility():
    """测试年化波动率计算"""
    returns = pd.DataFrame({
        'stock1': np.random.normal(0.001, 0.02, 100),
        'stock2': np.random.normal(0.002, 0.04, 100)
    })
    
    vol = calc_volatility(returns)
    
    assert isinstance(vol, pd.Series), "返回类型必须是 Series"
    assert all(vol > 0), "波动率应该都是正数"


def test_calc_max_drawdown():
    """测试最大回撤计算"""
    # 构造一个明显下跌的净值序列
    values = pd.Series([100, 90, 80, 90, 100])  # 先跌到 80 再涨回来
    
    max_dd, dd_series = calc_max_drawdown(values)
    
    assert isinstance(max_dd, float), "最大回撤应该是 float"
    assert -1 < max_dd < 0, "最大回撤应该在 -1 到 0 之间"
    # 允许±0.01 的误差
    tolerance = 0.01
    assert abs(max_dd - (-0.2)) < tolerance, f"理论最大回撤是 -20%，实际 {max_dd}"


def test_calc_sharpe_ratio():
    """测试夏普比率计算"""
    returns = pd.Series(np.random.normal(0.001, 0.02, 100))
    
    sharpe = calc_sharpe_ratio(returns)
    
    assert isinstance(sharpe, float), "夏普比率应该是 float"


if __name__ == '__main__':
    pytest.main()