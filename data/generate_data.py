"""
Generate simulated e-commerce order data for RFM analysis.
Output: sample_data.csv with 8000+ order records.
"""
import pandas as pd
import numpy as np
from datetime import datetime, timedelta

np.random.seed(42)

n_customers = 600
n_orders = 8000

# Customer IDs
customer_ids = [f'C{str(i).zfill(5)}' for i in range(1, n_customers + 1)]

# Customer segments for realistic behavior
segments = {
    'high':   {'pct': 0.15, 'avg_order': 280,  'order_freq': 0.7},
    'medium': {'pct': 0.35, 'avg_order': 150,  'order_freq': 0.4},
    'low':    {'pct': 0.50, 'avg_order': 70,   'order_freq': 0.15},
}

# Assign segments
customer_segments = {}
for cid in customer_ids:
    r = np.random.random()
    if r < 0.15:
        customer_segments[cid] = 'high'
    elif r < 0.50:
        customer_segments[cid] = 'medium'
    else:
        customer_segments[cid] = 'low'

# Product categories
categories = ['手机数码', '家用电器', '服装鞋帽', '食品生鲜', '美妆个护', '家居用品', '图书文具', '运动户外']
category_weights = [0.12, 0.10, 0.22, 0.15, 0.13, 0.12, 0.08, 0.08]

# Date range: 2024-06-01 to 2026-06-01
start_date = datetime(2024, 6, 1)
end_date = datetime(2026, 6, 1)
days_range = (end_date - start_date).days

orders = []
for i in range(n_orders):
    cid = np.random.choice(customer_ids)
    seg = customer_segments[cid]
    seg_info = segments[seg]

    # More recent customers have higher chance of being selected
    # to create realistic recency distribution
    days_offset = int(np.random.exponential(30))
    days_offset = min(days_offset, days_range - 1)
    order_date = end_date - timedelta(days=days_offset)

    category = np.random.choice(categories, p=category_weights)
    avg_price = seg_info['avg_order']

    # Generate 1-5 items per order
    n_items = np.random.poisson(1.5) + 1
    unit_price = round(np.random.lognormal(np.log(avg_price / 2), 0.5), 2)
    quantity = n_items
    total_amount = round(unit_price * quantity * np.random.uniform(0.8, 1.2), 2)

    orders.append({
        'order_id': f'ORD{str(i+1).zfill(6)}',
        'customer_id': cid,
        'order_date': order_date.strftime('%Y-%m-%d'),
        'category': category,
        'unit_price': unit_price,
        'quantity': quantity,
        'total_amount': max(total_amount, 5.0),
        'payment_method': np.random.choice(['微信支付', '支付宝', '银行卡', '货到付款'], p=[0.45, 0.35, 0.12, 0.08])
    })

df = pd.DataFrame(orders)
df = df.sort_values('order_date').reset_index(drop=True)
df.to_csv('d:\\桌面\\resume1\\ecommerce-rfm-analysis\\data\\sample_data.csv', index=False, encoding='utf-8-sig')
print(f'Generated {len(df)} orders from {df["customer_id"].nunique()} customers')
print(f'Date range: {df["order_date"].min()} to {df["order_date"].max()}')
print(f'Total revenue: ¥{df["total_amount"].sum():,.2f}')
