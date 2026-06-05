# E-commerce RFM Customer Analysis

[![Python](https://img.shields.io/badge/Python-3.9%2B-blue)](https://www.python.org/)
[![Pandas](https://img.shields.io/badge/Pandas-1.5%2B-orange)](https://pandas.pydata.org/)
[![Jupyter](https://img.shields.io/badge/Jupyter-Notebook-green)](https://jupyter.org/)

A data analysis project that applies the **RFM model** (Recency, Frequency, Monetary) to segment e-commerce customers and generate actionable business recommendations.

## 📊 Project Overview

- **Data**: 8,000 simulated orders from 600 customers (Sep 2025 - Jun 2026)
- **Method**: RFM scoring with quintile-based segmentation
- **Output**: Customer segments, visual reports, and operation strategies

## 🔍 Analysis Process

1. **Data Loading & Cleaning** — Check missing values, duplicates, data types
2. **RFM Calculation** — Compute Recency, Frequency, Monetary per customer
3. **Customer Segmentation** — Score-based classification (5 segments)
4. **Visualization** — Segment distribution, revenue contribution, trends
5. **Business Insights** — Targeted strategies for each segment

## 📁 File Structure

```
├── data/
│   ├── sample_data.csv          # Raw e-commerce order data
│   └── generate_data.py         # Data generation script
├── notebooks/
│   └── rfm_analysis.ipynb       # Main analysis notebook
├── outputs/
│   ├── rfm_distribution.png     # RFM metric distributions
│   ├── rfm_segments_pie.png     # Customer segment pie chart
│   ├── revenue_by_segment.png   # Revenue contribution by segment
│   ├── category_revenue.png     # Sales by product category
│   └── monthly_revenue_trend.png# Monthly revenue trend
├── README.md
└── requirements.txt
```

## 📈 Key Findings

| Segment | Characteristics | Strategy |
|---------|----------------|----------|
| **Core High-Value** | Recent, frequent, high spending | VIP perks, loyalty program |
| **Developing** | Moderate activity, growth potential | Up-sell, cross-sell campaigns |
| **At-Risk** | Previously valuable, inactive | Re-engagement discounts |
| **New Users** | First purchase only | Second-purchase incentives |
| **Lost** | Long inactive, low value | Low-cost bulk campaign |

## 🚀 How to Run

```bash
pip install -r requirements.txt
jupyter notebook notebooks/rfm_analysis.ipynb
```

## 🛠️ Tech Stack

- Python (Pandas, NumPy)
- Matplotlib, Seaborn (visualization)
- Jupyter Notebook

---

*Project for learning purposes. Data is simulated.*
