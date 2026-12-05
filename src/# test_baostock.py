# test_baostock.py（新建在根目录）
import baostock as bs

print("开始测试 baostock...")

try:
    lg = bs.login()
    print(f"登录状态码：{lg.error_code}")
    print(f"登录信息：{lg.error_msg}")
    
    if lg.error_code == '0':
        rs = bs.query_history_k_data_plus(
            code='sh.600519',
            fields='date,close',
            start_date='20230101',
            end_date='20230105',  # 只查 5 天试试
            frequency='d',
            adjustflag="3"
        )
        
        print(f"查询状态码：{rs.error_code}")
        print(f"查询错误信息：{rs.error_msg}")
        
        df = rs.get_data()
        print(f"数据长度：{len(df)}")
        print(df.head())
        
        print("\n✅ baostock 正常可用！")
        
except Exception as e:
    print(f"\n❌ baostock 测试失败：{str(e)}")
    
finally:
    bs.logout()