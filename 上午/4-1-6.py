# 按销售人员汇总最终成交金额
sales_summary = analysis.groupby('salesperson')['final_amount'].sum().sort_values(ascending=False)
top_sales = sales_summary.index[0]
total_sales = sales_summary.iloc[0]
print(f'成交金额最高的销售人员: {top_sales}，总金额: {total_sales:.2f}')

# 该销售各地区的金额
region_detail = analysis[analysis['salesperson'] == top_sales].groupby('region')['final_amount'].sum().sort_values(ascending=False)
top_region = region_detail.index[0]
top_region_rev = region_detail.iloc[0]
region_share = top_region_rev / total_sales
print(f'核心地区: {top_region}，地区金额: {top_region_rev:.2f}，地区贡献率: {region_share:.1%}')

print(f'业务结论：{top_sales} 总成交 {total_sales:.2f} 元，其中 {top_region} 地区贡献 {top_region_rev:.2f} 元，占比 {region_share:.1%}，是其主要收入来源。')