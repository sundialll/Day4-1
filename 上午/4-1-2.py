# 创建 analysis 副本，新增计算列
analysis = orders.copy()

# 会员折扣映射
analysis['member_discount'] = np.where(
    analysis['member_level'] == '金卡', 0.10,
    np.where(analysis['member_level'] == '银卡', 0.05, 0.00)
)

analysis['gross_amount'] = analysis['quantity'] * analysis['unit_price']

# 应付金额：毛金额 * (1 - 会员折扣) * (1 - 优惠券比例)
analysis['payable_amount'] = (
    analysis['gross_amount'] * (1 - analysis['member_discount']) * (1 - analysis['coupon_rate'])
).round(2)

# 运费：应付≥1000免运费，否则20
analysis['shipping_fee'] = np.where(analysis['payable_amount'] >= 1000, 0, 20)

# 最终金额
analysis['final_amount'] = (analysis['payable_amount'] + analysis['shipping_fee']).round(2)

print(analysis[['order_id','gross_amount','member_discount','payable_amount','shipping_fee','final_amount']].head(8))