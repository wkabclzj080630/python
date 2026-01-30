'''
题目一：创建一个包含10名学生数学成绩的Series，成绩范围在50-100之间。
计算平均分、最高分、最低分，并找出高于平均分的学生人数。
'''
import pandas as pd
import numpy as np

# np.random.seed(42)
# values = np.random.randint(50,101,10)
# indexes = []
# for i in range(1,11):
#     indexes.append('学生'+str(i))
# scores = pd.Series(values,indexes)
# # print(scores)
# print('平均分：',scores.mean())
# print('最高分：',scores.max())
# print('最低分：',scores.min())
# mean = scores.mean()
# print('高于平均分的人数：',len(scores[scores>mean]))
# print('高于平均分的人数：',scores[scores>mean].count())

'''
题目二：温度数据分析
 给定某城市一周每天的最高温度Series，完成以下任务：
 -找出温度超过30度的天数
 -计算平均温度
 -将温度从高到低排序
 -找出温度变化最大的两天
 temperatures = pd.Series([28,31,29,32,30,27,33]),index=['周一','周二','周三','周四','周五','周六','周日']
'''
# temperatures = pd.Series([28, 31, 29, 32, 30, 27, 33],index=['周一', '周二', '周三', '周四', '周五', '周六', '周日'])
# print('温度超过30度的天数：',temperatures[temperatures>30].count())
# print('平均温度：',temperatures.mean())
# T2 = temperatures.sort_values(ascending=False)
# print('温度从高到低排序：',T2)
# # 找出温度变化最大的两天
# T3 = temperatures.diff().abs()  #计算Series的变化值
# print('温度变化最大的两天:',*(T3.sort_values(ascending=False).keys()[:2].tolist()))

'''
题目三：股票价格分析
 给定某股票连续10个交易日的收盘价Series：
 -计算每日收益率（当日收盘价/前日收盘价-1）
 -找出收益率最高和最低的日期
 -计算波动率（收益率的标准差）
prices = pd.Series([102.3,103.5,105.1,104.8,106.2,107.0,106.5,108.1,109.3,110.2],index=pd.date_range('2023-01-01',periods=10))
'''
# date = pd.date_range('2026-01-01',periods=6)
# prices = pd.Series([102.3,103.5,105.1,104.8,106.2,107.0,106.5,108.1,109.3,110.2],index=pd.date_range('2023-01-01',periods=10))
# print('每日收益率：\n',prices.pct_change())
# stock_yield = prices.pct_change()
# print('收益率最高的日期',[stock_yield.idxmax()])
# print('收益率最低的日期',stock_yield.idxmin())
# print('波动率：',stock_yield.std())

'''
题目四：销售数据分析
某产品过去12个月的销售量Series：
sales = pd.Series([120, 135, 145, 160, 155, 170, 180, 175, 190, 200, 210, 220], index=pd.date_range('2022-01-01', periods=12, freq='M'))
- 计算季度平均销量（每3个月为一个季度）
- 找出销量最高的月份
- 计算月环比增长率
- 找出连续增长超过2个月的月份
'''
# sales = pd.Series([120, 135, 145, 160, 155, 170, 180, 175, 190, 200, 210, 220], index=pd.date_range('2022-01-01', periods=12, freq='ME'))
# # a = pd.date_range('2022-01-01', periods=12, freq='ME')
# # pd.date_range('2022-01-01', periods=12, freq='MS')
# print('季度平均销量：\n',sales.resample('QS').mean())
# #print('季度平均销量：\n',sales.resample('QS').mean(),index=['第一季度','第二季度','第三季度']))  #如果需要改变索引，需要重新赋值，这里先不做改变
# # print('年度平均销量：\n',sales.resample('YS').mean())
# print('销量最高的月份：',sales.idxmax())
# print('月环比增长率：\n',sales.pct_change())
# growth_rate = sales.pct_change()
# b = growth_rate>0
# print(b[b.rolling(3).sum()==3].keys().tolist())

'''
题目五：每小时销售数据分析
某商店每小时销售额Series：
-按天重采样计算每日总销售额
-计算每天营业时间（8:00-22:00）和非营业时间的销售额比例
-找出销售额最高的3个小时
np.random.seed(42)  
hourly_sales = pd.Series(np.random.randint(0, 100, 24),  
                         index=pd.date_range('2025-01-01', periods=24, freq='H'))
'''
np.random.seed(42)  
hourly_sales = pd.Series(np.random.randint(0, 100, 24),  
                         index=pd.date_range('2025-01-01', periods=24, freq='h'))
print('按天重采样的每日总销售额：',hourly_sales.sum())
day_sale = hourly_sales.resample('D').sum()
print('按天重采样的每日总销售额：',day_sale)
# bh_sale = hourly_sales.between_time('8:00','22:00')   #筛选一段时间内的Series
b = hourly_sales[(hourly_sales.index.hour>=8) & (hourly_sales.index.hour<=22)]
#mask = (hourly_sales.index.hour>=8) & ((hourly_sales.index.hour<=22))
#b = h[mask]
#print('营业时间和非营业时间的销售额比例：',bh_sale/(day_sale-bh_sale))
n_b = hourly_sales.drop(b.index) #非营业时间
#n_b = h[~mask]
print('营业时间和非营业时间的销售额比例：',b.sum()/n_b.sum())
print('销售额最高的3小时：',hourly_sales.nlargest(3).values)