def add_order_level(df):
    # 使用嵌套 np.where，不修改传入表
    level = np.where(df['final_amount'] >= 2000, '战略订单',
                     np.where(df['final_amount'] >= 1000, '重点订单', '普通订单'))
    return df.assign(order_level=level)

leveled_orders = analysis.pipe(add_order_level)
print(leveled_orders['order_level'].value_counts())