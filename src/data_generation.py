"""
Generate synthetic pricing dataset for the pricing engine
"""

import pandas as pd
import numpy as np
from config import NUM_RECORDS, RANDOM_SEED, DATA_FILE, CATEGORIES, SEASONS, DAYS_OF_WEEK

def generate_pricing_data(num_records=NUM_RECORDS, save_to_file=True):
    """
    Generate synthetic pricing dataset
    
    Parameters:
    -----------
    num_records : int
        Number of records to generate (default: 10000)
    save_to_file : bool
        Whether to save to CSV file (default: True)
    
    Returns:
    --------
    pandas.DataFrame
        Generated pricing dataset
    """
    np.random.seed(RANDOM_SEED)
    
    print(f"\n========== DATA GENERATION ==========")
    print(f"Generating {num_records:,} pricing records...")
    
    data = {
        'product_id': np.arange(1, num_records + 1),
        'product_category': np.random.choice(CATEGORIES, num_records),
        'base_price': np.random.uniform(50, 1000, num_records).round(2),
        'competitor_price': np.random.uniform(40, 1100, num_records).round(2),
        'demand_level': np.random.choice(['Low', 'Medium', 'High'], num_records, p=[0.3, 0.5, 0.2]),
        'stock_level': np.random.randint(10, 500, num_records),
        'season': np.random.choice(SEASONS, num_records),
        'day_of_week': np.random.choice(DAYS_OF_WEEK, num_records),
        'holiday_flag': np.random.choice([0, 1], num_records, p=[0.9, 0.1]),
        'customer_rating': np.round(np.random.uniform(2.0, 5.0, num_records), 1),
        'number_of_views': np.random.randint(10, 5000, num_records),
        'number_of_purchases': np.random.randint(0, 200, num_records),
        'discount_percentage': np.random.choice([0, 5, 10, 15, 20, 25, 30], num_records),
        'time_to_departure': np.random.randint(1, 365, num_records),  # for travel case
    }
    
    df = pd.DataFrame(data)
    
    # Generate target variable (current_price) with realistic relationships
    df['current_price'] = (
        df['base_price'] * 
        (1 + 0.15 * (df['demand_level'].map({'Low': -0.5, 'Medium': 0, 'High': 1}))) *
        (1 - 0.01 * df['discount_percentage']) *
        (1 + 0.01 * (df['customer_rating'] - 3.5)) *
        (1 + 0.05 * (df['holiday_flag']))
    ).round(2)
    
    # Add some noise
    df['current_price'] = (df['current_price'] * np.random.uniform(0.95, 1.05, num_records)).round(2)
    
    # Ensure prices are within reasonable bounds
    df['current_price'] = df['current_price'].clip(lower=10, upper=2000)
    
    if save_to_file:
        df.to_csv(DATA_FILE, index=False)
        print(f"✓ Data saved to: {DATA_FILE}")
    
    print(f"✓ Generated {len(df):,} records with {len(df.columns)} features")
    print(f"  Features: {', '.join(df.columns.tolist())}")
    
    return df

if __name__ == "__main__":
    generate_pricing_data()
