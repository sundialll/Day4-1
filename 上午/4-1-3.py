# 定义三个布尔条件
cond1 = analysis['region'].isin(['华东', '华南'])
cond2 = analysis['final_amount'] >= 700
cond3 = (analysis['quantity'] >= 2) | (analysis['member_level'] == '金卡')

# 组合筛选
mask = cond1 & cond2 & cond3
focus_orders = analysis.loc[mask, ['order_id','region','product','quantity','member_level','final_amount']]
focus_orders = focus_orders.sort_values('final_amount', ascending=False)
print(focus_orders)