"""
Exploratory Data Analysis (EDA) module
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from config import VIZ_DIR
import os

# Set style
sns.set_style("whitegrid")
plt.rcParams['figure.figsize'] = (12, 6)

def run_eda(df):
    """
    Perform comprehensive exploratory data analysis
    
    Parameters:
    -----------
    df : pandas.DataFrame
        Raw dataset
    
    Returns:
    --------
    None
    """
    print(f"\n========== EXPLORATORY DATA ANALYSIS ==========")
    
    # Basic statistics
    print(f"\nDataset Shape: {df.shape}")
    print(f"\nFirst few rows:")
    print(df.head())
    
    print(f"\nData Types:")
    print(df.dtypes)
    
    print(f"\nBasic Statistics:")
    print(df.describe())
    
    # Create visualizations
    print(f"\nGenerating visualizations...")
    
    # 1. Price Distribution
    fig, ax = plt.subplots(figsize=(12, 6))
    for category in df['product_category'].unique():
        category_data = df[df['product_category'] == category]['current_price']
        ax.hist(category_data, alpha=0.5, label=category, bins=30)
    
    ax.set_xlabel('Current Price ($)', fontsize=12)
    ax.set_ylabel('Frequency', fontsize=12)
    ax.set_title('Price Distribution by Product Category', fontsize=14, fontweight='bold')
    ax.legend()
    plt.tight_layout()
    plt.savefig(os.path.join(VIZ_DIR, '01_price_distribution.png'), dpi=300, bbox_inches='tight')
    plt.close()
    print("  ✓ Saved: 01_price_distribution.png")
    
    # 2. Demand vs Price
    fig, ax = plt.subplots(figsize=(12, 6))
    demand_colors = {'Low': 'blue', 'Medium': 'orange', 'High': 'red'}
    for demand in df['demand_level'].unique():
        demand_data = df[df['demand_level'] == demand]
        ax.scatter(demand_data['number_of_views'], demand_data['current_price'], 
                  label=demand, alpha=0.6, s=50, color=demand_colors[demand])
    
    ax.set_xlabel('Number of Views', fontsize=12)
    ax.set_ylabel('Current Price ($)', fontsize=12)
    ax.set_title('Demand vs Price Relationship', fontsize=14, fontweight='bold')
    ax.legend()
    plt.tight_layout()
    plt.savefig(os.path.join(VIZ_DIR, '02_demand_vs_price.png'), dpi=300, bbox_inches='tight')
    plt.close()
    print("  ✓ Saved: 02_demand_vs_price.png")
    
    # 3. Competitor Price Analysis
    fig, ax = plt.subplots(figsize=(12, 6))
    ax.scatter(df['base_price'], df['competitor_price'], alpha=0.5, s=50)
    # Add diagonal line
    max_price = max(df['base_price'].max(), df['competitor_price'].max())
    ax.plot([0, max_price], [0, max_price], 'r--', lw=2, label='Equal Price Line')
    
    ax.set_xlabel('Base Price ($)', fontsize=12)
    ax.set_ylabel('Competitor Price ($)', fontsize=12)
    ax.set_title('Base Price vs Competitor Price', fontsize=14, fontweight='bold')
    ax.legend()
    plt.tight_layout()
    plt.savefig(os.path.join(VIZ_DIR, '03_competitor_price_analysis.png'), dpi=300, bbox_inches='tight')
    plt.close()
    print("  ✓ Saved: 03_competitor_price_analysis.png")
    
    # 4. Seasonality Patterns
    fig, ax = plt.subplots(figsize=(12, 6))
    seasonal_data = df.groupby('season')['current_price'].agg(['mean', 'std'])
    seasonal_data.plot(kind='bar', ax=ax, color=['skyblue', 'lightcoral'])
    
    ax.set_xlabel('Season', fontsize=12)
    ax.set_ylabel('Price ($)', fontsize=12)
    ax.set_title('Average Price by Season', fontsize=14, fontweight='bold')
    ax.set_xticklabels(ax.get_xticklabels(), rotation=45)
    plt.tight_layout()
    plt.savefig(os.path.join(VIZ_DIR, '04_seasonality_patterns.png'), dpi=300, bbox_inches='tight')
    plt.close()
    print("  ✓ Saved: 04_seasonality_patterns.png")
    
    # 5. Correlation Heatmap
    numeric_cols = df.select_dtypes(include=[np.number]).columns.tolist()
    correlation_matrix = df[numeric_cols].corr()
    
    fig, ax = plt.subplots(figsize=(14, 10))
    sns.heatmap(correlation_matrix, annot=False, cmap='coolwarm', center=0, ax=ax, 
                cbar_kws={'label': 'Correlation'})
    ax.set_title('Feature Correlation Heatmap', fontsize=14, fontweight='bold')
    plt.tight_layout()
    plt.savefig(os.path.join(VIZ_DIR, '05_correlation_heatmap.png'), dpi=300, bbox_inches='tight')
    plt.close()
    print("  ✓ Saved: 05_correlation_heatmap.png")
    
    # 6. Category Analysis
    fig, ax = plt.subplots(figsize=(12, 6))
    category_stats = df.groupby('product_category')['current_price'].agg(['mean', 'median', 'std'])
    category_stats[['mean', 'median']].plot(kind='bar', ax=ax)
    
    ax.set_xlabel('Product Category', fontsize=12)
    ax.set_ylabel('Price ($)', fontsize=12)
    ax.set_title('Average and Median Price by Category', fontsize=14, fontweight='bold')
    ax.set_xticklabels(ax.get_xticklabels(), rotation=45)
    plt.tight_layout()
    plt.savefig(os.path.join(VIZ_DIR, '06_category_analysis.png'), dpi=300, bbox_inches='tight')
    plt.close()
    print("  ✓ Saved: 06_category_analysis.png")
    
    # 7. Sales vs Discount Analysis
    fig, ax = plt.subplots(figsize=(12, 6))
    discount_sales = df.groupby('discount_percentage')['number_of_purchases'].agg(['sum', 'mean'])
    ax.bar(discount_sales.index, discount_sales['sum'], alpha=0.7, color='steelblue')
    ax2 = ax.twinx()
    ax2.plot(discount_sales.index, discount_sales['mean'], color='red', marker='o', linewidth=2, label='Mean')
    
    ax.set_xlabel('Discount Percentage (%)', fontsize=12)
    ax.set_ylabel('Total Purchases', fontsize=12)
    ax2.set_ylabel('Mean Purchases', fontsize=12, color='red')
    ax.set_title('Impact of Discount on Sales', fontsize=14, fontweight='bold')
    plt.tight_layout()
    plt.savefig(os.path.join(VIZ_DIR, '07_sales_discount_analysis.png'), dpi=300, bbox_inches='tight')
    plt.close()
    print("  ✓ Saved: 07_sales_discount_analysis.png")
    
    # 8. Customer Rating Impact
    fig, ax = plt.subplots(figsize=(12, 6))
    rating_bins = pd.cut(df['customer_rating'], bins=5)
    rating_price = df.groupby(rating_bins)['current_price'].agg(['mean', 'count'])
    
    ax.bar(range(len(rating_price)), rating_price['mean'], alpha=0.7, color='green')
    ax.set_xlabel('Customer Rating Range', fontsize=12)
    ax.set_ylabel('Average Price ($)', fontsize=12)
    ax.set_title('Customer Rating Impact on Pricing', fontsize=14, fontweight='bold')
    ax.set_xticklabels([f"{i:.1f}-{i+0.8:.1f}" for i in np.linspace(2, 4.2, 5)], rotation=45)
    plt.tight_layout()
    plt.savefig(os.path.join(VIZ_DIR, '08_rating_impact.png'), dpi=300, bbox_inches='tight')
    plt.close()
    print("  ✓ Saved: 08_rating_impact.png")
    
    print(f"\n✓ EDA complete! Visualizations saved to: {VIZ_DIR}")

if __name__ == "__main__":
    from data_generation import generate_pricing_data
    
    df = generate_pricing_data(save_to_file=True)
    run_eda(df)
