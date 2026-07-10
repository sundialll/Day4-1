# 1. 行数、列数、所有列名
print('行数:', len(orders), '列数:', len(orders.columns))
print('列名:', list(orders.columns))

# 2. 分别取出单列 region 和 三列子集，并打印类型
region = orders['region']
subset = orders[['order_id', 'product', 'quantity']]
print('region 类型:', type(region), '| 三列子集类型:', type(subset))

# 3. iloc 第4～8行（索引4到8，即第5到第9行），前4列
print(orders.iloc[4:9, :4])

# 4. loc 找出“华东”订单，仅展示 order_id、product、member_level
print(orders.loc[orders['region'] == '华东', ['order_id', 'product', 'member_level']])