"""
Exploratory Data Analysis (EDA) Script
DecodeLabs Industrial Training - Project 2
Dataset: E-Commerce Orders | 1,200 records | 14 columns
"""

import pandas as pd
import numpy as np

DATA_PATH = "data/dataset.xlsx"
OUTPUT_STATS = "output/eda_summary_statistics.csv"
OUTPUT_MONTHLY = "output/monthly_revenue.csv"
OUTPUT_PRODUCT = "output/product_analysis.csv"
OUTPUT_OUTLIERS = "output/outliers_flagged.csv"


def load_data():
    df = pd.read_excel(DATA_PATH)
    df['Month'] = df['Date'].dt.to_period('M')
    df['Year'] = df['Date'].dt.year
    print(f"[LOAD] {len(df)} records | {len(df.columns)} columns")
    return df


# ── PHASE 1: Descriptive Statistics ─────────────────────────────────────────

def descriptive_statistics(df):
    print("\n[PHASE 1] Descriptive Statistics")
    numeric = df[['Quantity', 'UnitPrice', 'ItemsInCart', 'TotalPrice']]
    stats = numeric.describe().T
    stats['median'] = numeric.median()
    stats['skewness'] = numeric.skew()
    stats = stats[['count', 'mean', 'median', '50%', 'std', 'min', '25%', '75%', 'max', 'skewness']]
    stats.columns = ['Count', 'Mean', 'Median', 'P50', 'Std Dev', 'Min', 'Q1', 'Q3', 'Max', 'Skewness']
    stats = stats.drop(columns=['P50'])
    print(stats.round(2).to_string())
    stats.round(2).to_csv(OUTPUT_STATS)
    return stats


# ── PHASE 2: Outlier Detection (IQR Method) ─────────────────────────────────

def detect_outliers(df):
    print("\n[PHASE 2] Outlier Detection — IQR Method on TotalPrice")
    Q1 = df['TotalPrice'].quantile(0.25)
    Q3 = df['TotalPrice'].quantile(0.75)
    IQR = Q3 - Q1
    lower = Q1 - 1.5 * IQR
    upper = Q3 + 1.5 * IQR
    outliers = df[(df['TotalPrice'] < lower) | (df['TotalPrice'] > upper)].copy()
    outliers['Flag'] = 'OUTLIER'
    print(f"  IQR: {IQR:.2f} | Lower fence: {lower:.2f} | Upper fence: {upper:.2f}")
    print(f"  Outliers detected: {len(outliers)}")
    print(outliers[['OrderID', 'Product', 'TotalPrice']].to_string(index=False))
    outliers.to_csv(OUTPUT_OUTLIERS, index=False)
    return outliers, lower, upper


# ── PHASE 3: Trend Analysis ──────────────────────────────────────────────────

def trend_analysis(df):
    print("\n[PHASE 3] Trend Analysis")

    monthly = df.groupby('Month')['TotalPrice'].agg(['sum', 'count', 'mean']).reset_index()
    monthly.columns = ['Month', 'Revenue', 'Orders', 'AvgOrderValue']
    monthly['Month'] = monthly['Month'].astype(str)
    monthly.to_csv(OUTPUT_MONTHLY, index=False)
    print(f"  Peak revenue month: {monthly.loc[monthly['Revenue'].idxmax(), 'Month']} "
          f"(₹{monthly['Revenue'].max():,.2f})")
    print(f"  Lowest revenue month: {monthly.loc[monthly['Revenue'].idxmin(), 'Month']} "
          f"(₹{monthly['Revenue'].min():,.2f})")

    product = df.groupby('Product')['TotalPrice'].agg(['sum', 'mean', 'count']).reset_index()
    product.columns = ['Product', 'TotalRevenue', 'AvgOrderValue', 'OrderCount']
    product = product.sort_values('TotalRevenue', ascending=False)
    product.to_csv(OUTPUT_PRODUCT, index=False)
    print("\n  Revenue by Product:")
    print(product.to_string(index=False))

    return monthly, product


# ── PHASE 4: Distribution & Correlation ─────────────────────────────────────

def distribution_correlation(df):
    print("\n[PHASE 4] Correlation Matrix (Numeric Variables)")
    corr = df[['Quantity', 'UnitPrice', 'ItemsInCart', 'TotalPrice']].corr().round(3)
    print(corr.to_string())

    print("\n  Key Correlations:")
    print(f"  UnitPrice ↔ TotalPrice : {corr.loc['UnitPrice','TotalPrice']:.3f} (strong positive)")
    print(f"  Quantity  ↔ TotalPrice : {corr.loc['Quantity','TotalPrice']:.3f} (moderate positive)")
    return corr


# ── PHASE 5: Categorical Breakdown ──────────────────────────────────────────

def categorical_analysis(df):
    print("\n[PHASE 5] Categorical Analysis")

    total = len(df)
    cancelled = len(df[df['OrderStatus'] == 'Cancelled'])
    returned = len(df[df['OrderStatus'] == 'Returned'])
    print(f"  Cancellation rate : {cancelled/total*100:.1f}%")
    print(f"  Return rate       : {returned/total*100:.1f}%")
    print(f"  Combined loss rate: {(cancelled+returned)/total*100:.1f}%")

    print("\n  Avg Order Value by Payment Method:")
    pay = df.groupby('PaymentMethod')['TotalPrice'].mean().sort_values(ascending=False).round(2)
    print(pay.to_string())

    print("\n  Revenue by Referral Source:")
    ref = df.groupby('ReferralSource')['TotalPrice'].sum().sort_values(ascending=False).round(2)
    print(ref.to_string())

    return cancelled, returned, pay, ref


# ── PHASE 6: Key Insights Summary ───────────────────────────────────────────

def key_insights(df, monthly, product, outliers):
    print("\n" + "="*60)
    print("  KEY BUSINESS INSIGHTS")
    print("="*60)
    total_rev = df['TotalPrice'].sum()
    print(f"  Total Revenue (all time) : ₹{total_rev:,.2f}")
    print(f"  Avg Order Value          : ₹{df['TotalPrice'].mean():,.2f}")
    print(f"  Median Order Value       : ₹{df['TotalPrice'].median():,.2f}")
    print(f"  Top Product (revenue)    : {product.iloc[0]['Product']}")
    peak = monthly.loc[monthly['Revenue'].idxmax()]
    print(f"  Peak Month               : {peak['Month']} (₹{peak['Revenue']:,.2f})")
    print(f"  High-Value Outliers      : {len(outliers)} orders above ₹3,300")
    total = len(df)
    loss = len(df[df['OrderStatus'].isin(['Cancelled', 'Returned'])])
    print(f"  Revenue at Risk          : {loss/total*100:.1f}% orders cancelled/returned")
    print("="*60)


if __name__ == "__main__":
    df = load_data()
    stats = descriptive_statistics(df)
    outliers, lower, upper = detect_outliers(df)
    monthly, product = trend_analysis(df)
    corr = distribution_correlation(df)
    cancelled, returned, pay, ref = categorical_analysis(df)
    key_insights(df, monthly, product, outliers)
    print("\n[DONE] All outputs saved to output/")
