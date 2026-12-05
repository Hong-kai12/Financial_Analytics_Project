"""股票数据加载模块"""
import baostock as bs
import pandas as pd
class StockDataLoader:
    """股票数据加载类"""
    
    def __init__(self, start_date='20230101', end_date='20241231'):
        self.start_date = start_date
        self.end_date = end_date
        self._login()
        
    def _login(self):
        """登录系统"""
        lg = bs.login()
        if lg.error_code != '0':
            raise Exception(f"Baostock 登录失败：{lg.error_msg}")
    
    def download_stock_data(self, stocks_dict):
        """下载多只股票数据
        
        成功流程:
        1. 逐个股票查询
        2. 检查返回是否有数据
        3. 处理日期格式 + 数值类型
        4. 合并所有股票数据
            
        Args:
            stocks_dict: {'code': 'name'} 格式的股票字典
            
        Returns:
            DataFrame: 合并后的价格表
        """
        data_dict = {}
        
        # ⭐ 成功主流程：逐个下载股票
        for code, name in stocks_dict.items():
            print(f"\n📥 {name} 开始获取...")
            
            # 步骤 1: 发起请求
            rs = bs.query_history_k_data_plus(
                code=code,
                fields='date,close',
                start_date=self.start_date,
                end_date=self.end_date,
                frequency='d',
                adjustflag="3"
            )
            
            # 步骤 2: 检查是否查询成功
            if rs.error_code != '0': # type: ignore
                print(f"❌ {name} 查询失败：{rs.error_msg}") # type: ignore
                continue
            
            # 步骤 3: 获取原始数据
            df_raw = rs.get_data() # type: ignore
            
            if df_raw.empty:
                print(f"⚠️ {name} 无可用数据")
                continue
            
            # 步骤 4: 数据处理（清洗→转换→存储）
            df_raw['日期'] = pd.to_datetime(df_raw['date'])
            df_raw.set_index('日期', inplace=True)
            df_raw[name] = df_raw['close'].astype(float)
            data_dict[name] = df_raw[[name]]
            
            print(f"✓ {name}: {len(df_raw)}条数据已就绪")
        
        # 步骤 5: 最终结果检查
        if not data_dict:
            raise Exception("❗ 没有成功获取任何股票数据")
        
        return pd.concat(data_dict.values(), axis=1)
    
    def logout(self):
        """登出系统"""
        bs.logout()