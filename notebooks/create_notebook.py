#!/usr/bin/env python
"""
Helper script to create the RFM analysis Jupyter Notebook file.
Run this to generate rfm_analysis.ipynb
"""
import json

cells = []

def add_md(source_lines):
    cells.append({
        "cell_type": "markdown",
        "metadata": {},
        "source": [line + '\n' for line in source_lines]
    })

def add_code(source_lines):
    cells.append({
        "cell_type": "code",
        "execution_count": None,
        "metadata": {},
        "outputs": [],
        "source": [line + '\n' for line in source_lines]
    })

# ====== Title ======
add_md([
    "# 电商用户复购行为分析 (RFM Model)",
    "",
    "基于 RFM 模型对电商用户进行分层分析，识别高价值用户和潜在流失用户，提出差异化运营策略。",
    "",
    "## 分析流程",
    "1. 数据加载与概览",
    "2. 数据清洗与预处理",
    "3. RFM 指标计算（Recency, Frequency, Monetary）",
    "4. 用户分层与标签",
    "5. 可视化分析",
    "6. 结论与运营建议"
])

# ====== Imports ======
add_code([
    "import pandas as pd",
    "import numpy as np",
    "import matplotlib.pyplot as plt",
    "import seaborn as sns",
    "import warnings",
    "warnings.filterwarnings('ignore')",
    "",
    "# 设置中文显示",
    "plt.rcParams['font.sans-serif'] = ['SimHei', 'Microsoft YaHei', 'DejaVu Sans']",
    "plt.rcParams['axes.unicode_minus'] = False",
    "sns.set_style('whitegrid')",
    "print('Libraries loaded successfully')"
])

# ====== Load Data ======
add_md([
    "## 1. 数据加载与概览"
])

add_code([
    "df = pd.read_csv('../data/sample_data.csv')",
    "print(f'数据量：{df.shape[0]} 条')",
    "print(f'字段数：{df.shape[1]} 个')",
    "print()",
    "df.head()"
])

add_code([
    "df.info()"
])

add_code([
    "df.describe()"
])

add_md([
    "## 2. 数据清洗与预处理"
])

add_code([
    "# 检查缺失值",
    "missing = df.isnull().sum()",
    "print('缺失值检查：')",
    "print(missing[missing > 0] if any(missing > 0) else '无缺失值')"
])

add_code([
    "# 检查重复订单",
    "dup = df.duplicated('order_id').sum()",
    "print(f'重复订单数：{dup}')",
    "",
    "# 转换日期格式",
    "df['order_date'] = pd.to_datetime(df['order_date'])",
    "print(f'日期范围：{df[\"order_date\"].min()} ~ {df[\"order_date\"].max()}')"
])

add_code([
    "# 客户订单统计概览",
    "customer_stats = df.groupby('customer_id').agg(",
    "    order_count=('order_id', 'nunique'),",
    "    total_spent=('total_amount', 'sum'),",
    "    avg_order_value=('total_amount', 'mean')",
    ").reset_index()",
    "",
    "print(f'总客户数：{len(customer_stats)}')",
    "print(f'平均下单次数：{customer_stats[\"order_count\"].mean():.2f}')",
    "print(f'平均客单价：{customer_stats[\"avg_order_value\"].mean():.2f}')",
    "print(f'客户平均消费：{customer_stats[\"total_spent\"].mean():.2f}')"
])

# ====== RFM Calculation ======
add_md([
    "## 3. RFM 指标计算",
    "",
    "- **Recency (R)**：客户最近一次购买距今的天数（越小越好）",
    "- **Frequency (F)**：客户在分析周期内的购买次数（越大越好）",
    "- **Monetary (M)**：客户在分析周期内的总消费金额（越大越好）"
])

add_code([
    "# 设定分析基准日期",
    "analysis_date = df['order_date'].max() + pd.Timedelta(days=1)",
    "print(f'基准日期：{analysis_date.date()}')",
    "",
    "# 计算 RFM 指标",
    "rfm = df.groupby('customer_id').agg(",
    "    recency=('order_date', lambda x: (analysis_date - x.max()).days),",
    "    frequency=('order_id', 'nunique'),",
    "    monetary=('total_amount', 'sum')",
    ").reset_index()",
    "",
    "print('RFM 指标计算完成：')",
    "print(f'R - 最近购买距今：{rfm[\"recency\"].min()} ~ {rfm[\"recency\"].max()} 天')",
    "print(f'F - 购买次数：{rfm[\"frequency\"].min()} ~ {rfm[\"frequency\"].max()} 次')",
    "print(f'M - 消费金额：¥{rfm[\"monetary\"].min():.2f} ~ ¥{rfm[\"monetary\"].max():.2f}')",
    "rfm.head()"
])

add_code([
    "# 查看 RFM 分布",
    "fig, axes = plt.subplots(1, 3, figsize=(16, 4))",
    "",
    "sns.histplot(rfm['recency'], bins=30, kde=True, ax=axes[0], color='#2b7a78')",
    "axes[0].set_title('Recency 分布（最近购买天数）')",
    "",
    "sns.histplot(rfm['frequency'], bins=30, kde=True, ax=axes[1], color='#3aafa9')",
    "axes[1].set_title('Frequency 分布（购买次数）')",
    "",
    "sns.histplot(rfm['monetary'], bins=30, kde=True, ax=axes[2], color='#17252a')",
    "axes[2].set_title('Monetary 分布（总消费额）')",
    "",
    "plt.tight_layout()",
    "plt.savefig('../outputs/rfm_distribution.png', dpi=150, bbox_inches='tight')",
    "plt.show()"
])

# ====== RFM Scoring ======
add_md([
    "## 4. 用户分层与标签",
    "",
    "采用五分位法对 R、F、M 分别打分（1~5 分），然后计算综合 RFM 得分。"
])

add_code([
    "# 五分位打分",
    "rfm['R_score'] = pd.qcut(rfm['recency'], 5, labels=[5, 4, 3, 2, 1])",
    "rfm['F_score'] = pd.qcut(rfm['frequency'].rank(method='first'), 5, labels=[1, 2, 3, 4, 5])",
    "rfm['M_score'] = pd.qcut(rfm['monetary'].rank(method='first'), 5, labels=[1, 2, 3, 4, 5])",
    "",
    "# 转为数值",
    "for col in ['R_score', 'F_score', 'M_score']:",
    "    rfm[col] = rfm[col].astype(int)",
    "",
    "# 综合得分",
    "rfm['RFM_score'] = rfm['R_score'] + rfm['F_score'] + rfm['M_score']",
    "print('打分完成')",
    "rfm.head()"
])

add_code([
    "# 定义用户分层规则",
    "def segment_customer(row):",
    "    r, f, m = row['R_score'], row['F_score'], row['M_score']",
    "    if r >= 4 and f >= 4 and m >= 4:",
    "        return '核心高价值用户'",
    "    elif r >= 3 and f >= 3 and m >= 3:",
    "        return '重要发展用户'",
    "    elif r <= 2 and f >= 3 and m >= 3:",
    "        return '重要挽留用户'",
    "    elif r >= 4 and f <= 2 and m <= 2:",
    "        return '新用户'",
    "    elif r <= 2 and f <= 2 and m <= 2:",
    "        return '一般流失用户'",
    "    else:",
    "        return '普通用户'",
    "",
    "rfm['segment'] = rfm.apply(segment_customer, axis=1)",
    "",
    "# 分层统计",
    "segment_counts = rfm['segment'].value_counts()",
    "print('用户分层结果：')",
    "for seg, count in segment_counts.items():",
    "    print(f'  {seg}: {count} 人 ({count/len(rfm)*100:.1f}%)')"
])

add_code([
    "# 各层的 RFM 均值",
    "segment_summary = rfm.groupby('segment')[['recency', 'frequency', 'monetary']].mean().round(1)",
    "segment_summary['人数'] = rfm.groupby('segment').size()",
    "segment_summary['占比'] = (segment_summary['人数'] / len(rfm) * 100).round(1).astype(str) + '%'",
    "segment_summary"
])

# ====== Visualizations ======
add_md([
    "## 5. 可视化分析"
])

add_code([
    "# 用户分层占比饼图",
    "colors = ['#2b7a78', '#3aafa9', '#f0a500', '#e07a5f', '#81b29a', '#8d99ae']",
    "plt.figure(figsize=(8, 6))",
    "plt.pie(segment_counts.values, labels=segment_counts.index, autopct='%1.1f%%',",
    "        colors=colors[:len(segment_counts)], startangle=90, textprops={'fontsize': 12})",
    "plt.title('用户分层占比', fontsize=15, fontweight='bold', pad=20)",
    "plt.savefig('../outputs/rfm_segments_pie.png', dpi=150, bbox_inches='tight')",
    "plt.show()"
])

add_code([
    "# 各层用户贡献分析",
    "seg_revenue = rfm.groupby('segment')['monetary'].sum().sort_values(ascending=False)",
    "seg_customers = rfm.groupby('segment').size()",
    "",
    "fig, axes = plt.subplots(1, 2, figsize=(14, 5))",
    "",
    "# 消费贡献",
    "bars1 = axes[0].bar(seg_revenue.index, seg_revenue.values, color=colors[:len(seg_revenue)])",
    "axes[0].set_title('各层用户总消费贡献', fontsize=13, fontweight='bold')",
    "axes[0].tick_params(axis='x', rotation=30)",
    "for bar, val in zip(bars1, seg_revenue.values):",
    "    axes[0].text(bar.get_x() + bar.get_width()/2, bar.get_height() + 5000,",
    "                 f'¥{val/10000:.1f}万', ha='center', fontsize=10, fontweight='bold')",
    "",
    "# 人均消费",
    "seg_avg = seg_revenue / seg_customers",
    "bars2 = axes[1].bar(seg_avg.index, seg_avg.values, color=colors[:len(seg_avg)])",
    "axes[1].set_title('各层用户人均消费', fontsize=13, fontweight='bold')",
    "axes[1].tick_params(axis='x', rotation=30)",
    "for bar, val in zip(bars2, seg_avg.values):",
    "    axes[1].text(bar.get_x() + bar.get_width()/2, bar.get_height() + 10,",
    "                 f'¥{val:.0f}', ha='center', fontsize=10, fontweight='bold')",
    "",
    "plt.tight_layout()",
    "plt.savefig('../outputs/revenue_by_segment.png', dpi=150, bbox_inches='tight')",
    "plt.show()"
])

add_code([
    "# 各品类销量分布",
    "category_sales = df.groupby('category').agg(",
    "    销量=('quantity', 'sum'),",
    "    销售额=('total_amount', 'sum')",
    ").sort_values('销售额', ascending=False)",
    "",
    "fig, ax = plt.subplots(figsize=(12, 5))",
    "bars = ax.bar(category_sales.index, category_sales['销售额'].values, color='#3aafa9', edgecolor='white')",
    "ax.set_title('各品类销售额分布', fontsize=14, fontweight='bold')",
    "ax.tick_params(axis='x', rotation=30)",
    "for bar, val in zip(bars, category_sales['销售额'].values):",
    "    ax.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 3000,",
    "            f'¥{val/10000:.1f}万', ha='center', fontsize=9)",
    "plt.tight_layout()",
    "plt.savefig('../outputs/category_revenue.png', dpi=150, bbox_inches='tight')",
    "plt.show()"
])

add_code([
    "# 月销售额趋势",
    "df['year_month'] = df['order_date'].dt.to_period('M')",
    "monthly_revenue = df.groupby('year_month')['total_amount'].sum()",
    "",
    "plt.figure(figsize=(14, 5))",
    "plt.plot(monthly_revenue.index.astype(str), monthly_revenue.values, marker='o',",
    "         color='#2b7a78', linewidth=2, markersize=5)",
    "plt.title('月销售额趋势', fontsize=14, fontweight='bold')",
    "plt.xlabel('月份')",
    "plt.ylabel('销售额（¥）')",
    "plt.xticks(rotation=45)",
    "plt.grid(True, alpha=0.3)",
    "plt.savefig('../outputs/monthly_revenue_trend.png', dpi=150, bbox_inches='tight')",
    "plt.show()"
])

# ====== Insights ======
add_md([
    "## 6. 结论与运营建议",
    "",
    "### 核心发现",
    "",
    "| 用户分层 | 占比 | 消费贡献 | 特征 |",
    "|---------|------|---------|------|",
    "| 核心高价值用户 | 占比最小 | 贡献最大 | 最近购买、高频、高消费 |",
    "| 重要发展用户 | 中等 | 中等偏高 | 有一定活跃度，有提升空间 |",
    "| 重要挽留用户 | 关注重点 | 曾经高价值 | 长时间未购买，需召回 |",
    "| 新用户 | 占比可观 | 较低 | 刚完成首次购买 |",
    "| 一般流失用户 | 占比最大 | 贡献低 | 长期未购买 |",
    "",
    "### 运营策略建议",
    "",
    "1. **核心高价值用户** — 维护为主，提供专属会员权益、优先客服、生日礼包，保持粘性",
    "2. **重要发展用户** — 提升客单价和频次，推送关联推荐、满减券、会员升级激励",
    "3. **重要挽留用户** — 召回优先，发送限时折扣券、短信提醒、老用户专享活动",
    "4. **新用户** — 引导二次购买，推送新用户专享券、7日回访、推荐有礼",
    "5. **一般流失用户** — 低成本唤醒，大促节点统一触达，重点放在高潜力客户上"
])

add_code([
    "print('=== 分析完成 ===')",
    "print(f'共分析 {len(rfm)} 名客户，分为 {len(segment_counts)} 个层级')",
    "print(f'核心高价值用户 {segment_counts.get(\"核心高价值用户\", 0)} 人，贡献了 ¥{seg_revenue.get(\"核心高价值用户\", 0)/10000:.1f} 万')"
])

# ====== Build Notebook ======
notebook = {
    "nbformat": 4,
    "nbformat_minor": 5,
    "metadata": {
        "kernelspec": {
            "display_name": "Python 3",
            "language": "python",
            "name": "python3"
        },
        "language_info": {
            "name": "python",
            "version": "3.10.0"
        }
    },
    "cells": cells
}

import os
output_path = os.path.join(os.path.dirname(__file__), '..', 'notebooks', 'rfm_analysis.ipynb')
with open(output_path, 'w', encoding='utf-8') as f:
    json.dump(notebook, f, ensure_ascii=False, indent=1)

print(f'Notebook created: {output_path}')
print(f'Total cells: {len(cells)}')
