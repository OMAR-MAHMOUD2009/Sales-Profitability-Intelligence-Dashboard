import os
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# Set publication style
sns.set_theme(style="whitegrid")
plt.rcParams.update({
    'font.family': 'sans-serif',
    'font.size': 11,
    'axes.labelsize': 12,
    'axes.titlesize': 14,
    'xtick.labelsize': 10,
    'ytick.labelsize': 10,
    'figure.titlesize': 16
})

def generate_eda_visualizations(csv_path: str, output_dir: str):
    """
    Generates publication-ready visualizations for Phase 5 Python EDA.
    """
    os.makedirs(output_dir, exist_ok=True)
    print(f"Loading cleaned dataset: {csv_path}")
    df = pd.read_csv(csv_path)

    # Palette definition
    PRIMARY = "#1f77b4"
    SECONDARY = "#ff7f0e"
    SUCCESS = "#2ca02c"
    DANGER = "#d62728"
    NEUTRAL = "#7f7f7f"

    # 1. Monthly Sales & Profit Trend
    print("Generating Figure 1: Monthly Sales & Profit Trend...")
    monthly = df.groupby('year_month').agg({'sales': 'sum', 'profit': 'sum'}).reset_index()
    
    fig, ax1 = plt.subplots(figsize=(12, 6))
    ax2 = ax1.twinx()
    
    line1 = ax1.plot(monthly['year_month'], monthly['sales'] / 1000, color=PRIMARY, marker='o', linewidth=2.5, label='Sales ($K)')
    line2 = ax2.plot(monthly['year_month'], monthly['profit'] / 1000, color=SUCCESS, marker='s', linewidth=2.5, linestyle='--', label='Profit ($K)')
    
    ax1.set_xlabel('Year-Month')
    ax1.set_ylabel('Total Sales ($ in Thousands)', color=PRIMARY)
    ax2.set_ylabel('Total Profit ($ in Thousands)', color=SUCCESS)
    ax1.tick_params(axis='x', rotation=90)
    
    # Title and Legend
    plt.title('Monthly Sales & Profit Performance (2011 - 2014)', pad=15, fontweight='bold')
    lines = line1 + line2
    labels = [l.get_label() for l in lines]
    ax1.legend(lines, labels, loc='upper left', frameon=True)
    plt.tight_layout()
    plt.savefig(os.path.join(output_dir, '01_monthly_sales_profit_trend.png'), dpi=300)
    plt.close()

    # 2. Category & Sub-Category Sales & Profit Breakdown
    print("Generating Figure 2: Sub-Category Sales & Profit Breakdown...")
    subcat = df.groupby(['category', 'sub_category']).agg({'sales': 'sum', 'profit': 'sum'}).reset_index()
    subcat = subcat.sort_values(by='sales', ascending=True)

    fig, ax = plt.subplots(figsize=(12, 8))
    y_pos = np.arange(len(subcat))
    height = 0.35

    rects1 = ax.barh(y_pos + height/2, subcat['sales'] / 1000, height, label='Sales ($K)', color=PRIMARY, alpha=0.85)
    rects2 = ax.barh(y_pos - height/2, subcat['profit'] / 1000, height, label='Profit ($K)', color=np.where(subcat['profit'] >= 0, SUCCESS, DANGER), alpha=0.85)

    ax.set_yticks(y_pos)
    ax.set_yticklabels(subcat['sub_category'])
    ax.set_xlabel('Amount ($ in Thousands)')
    ax.set_title('Sub-Category Sales vs. Profit Performance', pad=15, fontweight='bold')
    ax.legend(loc='lower right', frameon=True)
    plt.tight_layout()
    plt.savefig(os.path.join(output_dir, '02_category_subcategory_breakdown.png'), dpi=300)
    plt.close()

    # 3. Discount vs Profitability Analysis
    print("Generating Figure 3: Discount Impact on Profitability...")
    df['discount_tier'] = pd.cut(
        df['discount'],
        bins=[-0.01, 0.0, 0.10, 0.20, 0.40, 1.0],
        labels=['0% (No Discount)', '1%-10%', '11%-20%', '21%-40%', '>40% Heavy']
    )
    disc_summary = df.groupby('discount_tier', observed=False).agg(
        total_sales=('sales', 'sum'),
        total_profit=('profit', 'sum'),
        profit_margin=('profit', lambda x: (x.sum() / df.loc[x.index, 'sales'].sum()) * 100)
    ).reset_index()

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 6))

    colors = [SUCCESS, PRIMARY, SECONDARY, DANGER, "#800000"]
    ax1.bar(disc_summary['discount_tier'], disc_summary['total_profit'] / 1000, color=colors, alpha=0.9)
    ax1.axhline(0, color='black', linewidth=1)
    ax1.set_ylabel('Total Profit ($ in Thousands)')
    ax1.set_title('Total Profit by Discount Tier', fontweight='bold')
    ax1.tick_params(axis='x', rotation=30)

    for i, v in enumerate(disc_summary['total_profit'] / 1000):
        offset = 20 if v >= 0 else -40
        ax1.text(i, v + offset, f"${v:,.1f}K", ha='center', fontweight='bold', fontsize=9)

    ax2.plot(disc_summary['discount_tier'], disc_summary['profit_margin'], marker='o', color=DANGER, linewidth=3)
    ax2.axhline(0, color='black', linestyle='--', linewidth=1)
    ax2.set_ylabel('Profit Margin (%)')
    ax2.set_title('Profit Margin (%) by Discount Tier', fontweight='bold')
    ax2.tick_params(axis='x', rotation=30)

    for i, v in enumerate(disc_summary['profit_margin']):
        ax2.text(i, v + 2, f"{v:.1f}%", ha='center', fontweight='bold', fontsize=9)

    plt.suptitle('Discount Strategy Impact Analysis: Steep Discounts Destroy Value', fontsize=15, fontweight='bold', y=1.02)
    plt.tight_layout()
    plt.savefig(os.path.join(output_dir, '03_discount_vs_profitability.png'), dpi=300)
    plt.close()

    # 4. Customer Segment Matrix
    print("Generating Figure 4: Customer Segment Performance...")
    segment_df = df.groupby('segment').agg({'sales': 'sum', 'profit': 'sum'}).reset_index()
    
    fig, ax = plt.subplots(figsize=(8, 6))
    bars = ax.bar(segment_df['segment'], segment_df['sales'] / 1000, color=[PRIMARY, SECONDARY, SUCCESS], width=0.5)
    ax.set_ylabel('Total Sales ($ in Thousands)')
    ax.set_title('Sales Distribution by Customer Segment', pad=15, fontweight='bold')
    
    for bar in bars:
        height = bar.get_height()
        ax.text(bar.get_x() + bar.get_width()/2., height + 50, f"${height:,.1f}K", ha='center', va='bottom', fontweight='bold')

    plt.tight_layout()
    plt.savefig(os.path.join(output_dir, '04_customer_segment_matrix.png'), dpi=300)
    plt.close()

    # 5. Geographic Market Profit Margin
    print("Generating Figure 5: Regional Market Performance...")
    market_df = df.groupby('market').agg({'sales': 'sum', 'profit': 'sum'}).reset_index()
    market_df['margin_pct'] = (market_df['profit'] / market_df['sales']) * 100
    market_df = market_df.sort_values(by='sales', ascending=False)

    fig, ax = plt.subplots(figsize=(10, 6))
    sns.barplot(data=market_df, x='market', y='sales', palette='Blues_r', ax=ax)
    ax.set_ylabel('Total Sales ($)')
    ax.set_title('Sales Performance by Major Market Region', pad=15, fontweight='bold')

    for i, row in market_df.reset_index(drop=True).iterrows():
        ax.text(i, row['sales'] + 50000, f"Margin:\n{row['margin_pct']:.1f}%", ha='center', fontsize=9, fontweight='bold')

    plt.tight_layout()
    plt.savefig(os.path.join(output_dir, '05_geographic_profitability.png'), dpi=300)
    plt.close()

    print(f"All 5 EDA figures saved successfully to: {output_dir}")

if __name__ == "__main__":
    generate_eda_visualizations(
        csv_path="data/cleaned/superstore_cleaned.csv",
        output_dir="reports/figures"
    )
