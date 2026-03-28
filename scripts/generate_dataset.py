"""
Generate synthetic dataset for Dynamic Pricing Engine
Creates a realistic dataset with 10,000 rows containing product and pricing information
"""

import pandas as pd
import numpy as np
import os

# Set random seed for reproducibility
np.random.seed(42)

# Create output directory if it doesn't exist
os.makedirs('../data', exist_ok=True)

# Parameters
n_samples = 10000
categories = ['Electronics', 'Clothing', 'Home & Garden', 'Sports', 'Books', 'Beauty']
seasons = ['Spring', 'Summer', 'Fall', 'Winter']

# Generate synthetic data
data = {
    'product_id': np.arange(1, n_samples + 1),
    'product_category': np.random.choice(categories, n_samples),
    'base_price': np.random.uniform(10, 500, n_samples),
    'competitor_price': np.random.uniform(5, 550, n_samples),
    'demand_level': np.random.randint(1, 101, n_samples),  # 1-100
    'stock_level': np.random.randint(0, 500, n_samples),
    'season': np.random.choice(seasons, n_samples),
    'day_of_week': np.random.randint(1, 8, n_samples),  # 1=Monday, 7=Sunday
    'holiday_flag': np.random.choice([0, 1], n_samples, p=[0.9, 0.1]),
    'customer_rating': np.random.uniform(1, 5, n_samples),
    'number_of_views': np.random.randint(0, 1000, n_samples),
    'number_of_purchases': np.random.randint(0, 500, n_samples),
    'discount_percentage': np.random.uniform(0, 50, n_samples),
    'time_to_departure': np.random.randint(0, 365, n_samples),  # For travel case (in days)
}

# Create DataFrame
df = pd.DataFrame(data)

# Generate current_price (target variable) based on features
# Price increases with demand, competitor price, rating, and decreases with stock
df['current_price'] = (
    df['base_price'] * (1 + df['demand_level'] / 100) +
    (df['competitor_price'] - df['base_price']) * 0.3 +
    df['customer_rating'] * 5 +
    (100 - df['stock_level']) / 50 +
    df['holiday_flag'] * 20 -
    df['discount_percentage'] * 0.5 +
    np.random.normal(0, 10, n_samples)  # Add some noise
)

# Ensure prices are positive
df['current_price'] = df['current_price'].clip(lower=df['base_price'] * 0.5)

# Add some missing values (5% random)
missing_indices = np.random.choice(df.index, size=int(0.05 * len(df)), replace=False)
df.loc[missing_indices, 'customer_rating'] = np.nan

# Save to CSV
output_path = '../data/pricing_data.csv'
df.to_csv(output_path, index=False)

print(f"Dataset generated successfully!")
print(f"Output file: {output_path}")
print(f"Total rows: {len(df)}")
print(f"Total columns: {len(df.columns)}")
print(f"\nDataset Info:")
print(df.info())
print(f"\nFirst few rows:")
print(df.head())
print(f"\nStatistical Summary:")
print(df.describe())
