# Exploratory Data Analysis (EDA) — Project 2

**DecodeLabs Industrial Training | Batch 2026**

## Overview

This project performs a full Exploratory Data Analysis (EDA) on a cleaned e-commerce orders dataset (output of Project 1). The goal is to uncover hidden patterns, revenue trends, outliers, and statistical relationships — transforming raw numbers into actionable business insights.

## Dataset

| Property | Value |
|---|---|
| File | `data/dataset.xlsx` |
| Records | 1,200 rows |
| Columns | 14 |
| Domain | E-Commerce Orders |
| Date Range | Jan 2023 – Jun 2025 |

**Columns:** `OrderID`, `Date`, `CustomerID`, `Product`, `Quantity`, `UnitPrice`, `ShippingAddress`, `PaymentMethod`, `OrderStatus`, `TrackingNumber`, `ItemsInCart`, `CouponCode`, `ReferralSource`, `TotalPrice`

## Analysis Phases

| Phase | Description |
|---|---|
| Phase 1 | Descriptive Statistics — mean, median, std dev, skewness |
| Phase 2 | Outlier Detection — IQR method on TotalPrice |
| Phase 3 | Trend Analysis — monthly & product revenue |
| Phase 4 | Correlation Analysis — Pearson matrix |
| Phase 5 | Categorical Breakdown — status, payment, referral |
| Phase 6 | Key Insights Summary — 6 business findings |

## Key Findings

| # | Finding | Evidence |
|---|---|---|
| F1 | Right-skewed revenue distribution | Skewness = 0.89; mean ₹230 above median |
| F2 | UnitPrice is the primary revenue driver | Pearson r = 0.717 vs TotalPrice |
| F3 | 41.4% revenue at risk | 497 orders cancelled or returned |
| F4 | June seasonality peak | Jun 2024 = ₹68,068 (highest month) |
| F5 | 8 VIP-tier outlier orders | All above ₹3,330 — legitimate high-value purchases |
| F6 | Phone category underperforming | Lowest revenue (₹1,51,722) and order count (156) |

## Project Structure

```
├── data/
│   └── dataset.xlsx                  # Input dataset (cleaned from Project 1)
├── output/
│   ├── eda_summary_statistics.csv    # Descriptive stats table
│   ├── monthly_revenue.csv           # Monthly revenue breakdown
│   ├── product_analysis.csv          # Product-level revenue
│   └── outliers_flagged.csv          # 8 outlier orders flagged
├── docs/
│   └── eda_report.pdf                # Full professional EDA report
├── eda_analysis.py                   # Main EDA script
├── requirements.txt
└── README.md
```

## How to Run

```bash
# 1. Install dependencies
pip install -r requirements.txt

# 2. Run the EDA script
python eda_analysis.py
```

The script prints a full audit to the terminal and saves 4 CSV files to `output/`.  
The PDF report (`docs/eda_report.pdf`) is the primary deliverable.

## Tools Used

- **Python 3** — core language
- **pandas** — data analysis
- **numpy** — statistical calculations
- **openpyxl** — Excel file I/O
- **reportlab** — professional PDF report generation

## Outputs

| File | Description |
|---|---|
| `output/eda_summary_statistics.csv` | Five-number summary + skewness for all numeric columns |
| `output/monthly_revenue.csv` | Revenue, order count, avg order value per month |
| `output/product_analysis.csv` | Revenue breakdown by product category |
| `output/outliers_flagged.csv` | 8 orders flagged as high-value outliers (IQR method) |
| `docs/eda_report.pdf` | 8-section professional stakeholder report |
