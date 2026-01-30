'''
案例1：学生成绩分析
每位学生的成绩数据如下（字典形式）：
import pandas as pd
data = {
    '姓名': ['张三', '李四', '王五', '赵六', '孙七'],
    '数学': [95, 88, 92, 78, 85],
    '英语': [87, 90, 85, 92, 80],
    '物理': [91, 85, 88, 75, 82]
}
df = pd.DataFrame(data)
任务：
1. 计算每位学生的总分和平均分。
2. 找出数学成绩高于90分或英语成绩高于85分的学生。
3. 按总分从高到低排序，并输出前3名学生。
'''
import pandas as pd
import numpy as np
import pandas as pd
# data = {
#     '姓名': ['张三', '李四', '王五', '赵六', '孙七'],
#     '数学': [95, 88, 92, 78, 85],
#     '英语': [87, 90, 85, 92, 80],
#     '物理': [91, 85, 88, 75, 82]
# }
# scores = pd.DataFrame(data)
# print(scores[['数学','英语','物理']].sum(axis=1))
# scores['总分'] = scores[['数学','英语','物理']].sum(axis=1)
# scores['平均分'] = scores['总分']/3
# scores['平均分2'] = scores[['数学','英语','物理']].mean(axis=1)
# print(scores[(scores['数学']>90) | (scores['英语']>85)])
# print('总分从高到低排序：',scores.sort_values('总分',ascending=False).head(3))
# print('总分从高到低排序：',scores.nlargest(3,columns=['总分']))

'''
案例 2：销售数据分析
某商店销售数据如下：
import pandas as pd
data = {
    '产品': ['A', 'B', 'C', 'D', 'E'],
    '单价': [10, 15, 8, 12, 20],
    '销量': [100, 150, 200, 80, 60]
}
df = pd.DataFrame(data)
任务：
- 计算每种产品的总销售额（单价 × 销量）
- 找出销售额最高的产品
- 按销售额从高到低排序输出所有产品
'''
# data = {
#     '产品': ['A', 'B', 'C', 'D'],
#     '单价': [100, 150, 200, 120],
#     '销量': [50, 30, 20, 40]
# }
# df = pd.DataFrame(data)
# df['总销售额'] = df['单价']*df['销量']
# print(df.nlargest(1,columns=['总销售额']))
# print(df.sort_values('总销售额',ascending=False))

'''
案例3：电商用户行为分析
用户购买记录 DataFrame：
import pandas as pd
data = {
    '用户ID': [101, 102, 103, 104, 105],
    '用户名': ['Alice', 'Bob', 'Charlie', 'David', 'Eva'],
    '购买商品': ['手机', '耳机', '手机壳', '充电宝', '数据线'],
    '商品单价': [2999, 299, 49, 129, 39],
    '购买数量': [1, 2, 3, 1, 5]
}
df = pd.DataFrame(data)
任务：
- 计算每位用户的消费金额
- 找出消费金额最高的用户
- 计算所有用户的总消费金额
- 找出购买数量大于2的用户
'''
data = {
    '用户ID': [101, 102, 103, 104, 105],
    '用户名': ['Alice', 'Bob', 'Charlie', 'David', 'Eve'],
    '商品类别': ['电子产品', '服饰', '电子产品', '家居', '服饰'],
    '商品单价': [1200, 300, 800, 150, 200],
    '购买数量': [1, 3, 2, 5, 4]
}
df = pd.DataFrame(data)
df['总消费金额'] = df['商品单价']*df['购买数量']
# print(df.nlargest(1,columns=['总消费金额']))
# print(df['总消费金额'].mean())
print(df[df['商品类别']=='电子产品']['购买数量'].sum())
# print(df)