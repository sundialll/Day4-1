region_report = (
    analysis
    .pipe(add_order_level)
    .query('final_amount >= 500')
    .groupby(['region', 'order_level'])
    .agg(
        order_count=('order_id', 'count'),
        quantity_sum=('quantity', 'sum'),
        revenue_sum=('final_amount', 'sum'),
        revenue_mean=('final_amount', 'mean')
    )
    .sort_values('revenue_sum', ascending=False)
    .round(2)
)
print(region_report)