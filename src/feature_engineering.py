"""
Feature engineering module for creating new predictive features
"""

import pandas as pd
import numpy as np


def engineer_features(df):

    print("\n========== FEATURE ENGINEERING ==========")
    print(f"Initial features: {len(df.columns)}")

    df = df.copy()

    # --------------------
    # Price features
    # --------------------
    if 'competitor_price' in df.columns and 'base_price' in df.columns:

        df['price_gap'] = df['competitor_price'] - df['base_price']

        df['price_ratio'] = (
            df['competitor_price'] / df['base_price']
        ).replace([np.inf, -np.inf], 0)

        df['price_competitiveness'] = np.where(
            df['base_price'] < df['competitor_price'], 1, 0
        )

    # --------------------
    # Demand & stock
    # --------------------
    if 'stock_level' in df.columns:

        df['demand_stock_ratio'] = df['stock_level'] / (df['stock_level'] + 1)

        if 'number_of_purchases' in df.columns:
            df['stock_turnover'] = (
                df['number_of_purchases'] / (df['stock_level'] + 1)
            ).fillna(0)

    # --------------------
    # Customer engagement
    # --------------------
    if 'number_of_views' in df.columns and 'number_of_purchases' in df.columns:

        df['view_conversion_rate'] = (
            df['number_of_purchases'] / (df['number_of_views'] + 1)
        ).fillna(0)

        df['purchase_rate'] = (
            df['number_of_purchases'] / (df['number_of_views'] + 1)
        )

        df['engagement_score'] = (
            df['number_of_views'] + df['number_of_purchases']
        ) / 2

    # --------------------
    # Rating features
    # --------------------
    if 'customer_rating' in df.columns:

        df['rating_normalized'] = (df['customer_rating'] - 2.0) / 3.0
        df['rating_impact'] = df['customer_rating'] / 5.0

    # --------------------
    # Discount features
    # --------------------
    if 'discount_percentage' in df.columns:

        df['discount_flag'] = np.where(df['discount_percentage'] > 0, 1, 0)
        df['high_discount'] = np.where(df['discount_percentage'] >= 20, 1, 0)

    # --------------------
    # Time based features
    # --------------------
    if 'day_of_week' in df.columns:

        df['is_weekend'] = df['day_of_week'].isin(
            ['Saturday', 'Sunday']
        ).astype(int)

    else:
        df['is_weekend'] = 0

    if 'holiday_flag' in df.columns:
        df['is_holiday'] = df['holiday_flag']
    else:
        df['is_holiday'] = 0

    # --------------------
    # Seasonal demand
    # --------------------
    if 'season' in df.columns:

        seasonal_demand = {
            'Spring': 1.0,
            'Summer': 1.3,
            'Fall': 0.9,
            'Winter': 1.1
        }

        df['seasonal_demand_index'] = df['season'].map(seasonal_demand)

        if 'base_price' in df.columns:
            df['seasonal_demand_adjusted'] = (
                df['base_price'] * df['seasonal_demand_index']
            )

    # --------------------
    # Availability score
    # --------------------
    if 'stock_level' in df.columns:

        df['availability_score'] = np.minimum(
            df['stock_level'] / 100, 1.0
        )

    # --------------------
    # Demand level
    # --------------------
    if 'demand_level' in df.columns:

        demand_map = {'Low': 1, 'Medium': 5, 'High': 10}

        demand_values = df['demand_level'].map(demand_map)

        if 'base_price' in df.columns:
            df['price_per_demand_unit'] = df['base_price'] / (
                np.log(demand_values.replace(0, 1))
            )

        demand_score_map = {'Low': 0.3, 'Medium': 0.6, 'High': 1.0}
        df['demand_score'] = df['demand_level'].map(demand_score_map)

    # --------------------
    # Profitability
    # --------------------
    if (
        'customer_rating' in df.columns
        and 'discount_percentage' in df.columns
        and 'availability_score' in df.columns
    ):

        df['profitability_potential'] = (
            df['customer_rating']
            * df['availability_score']
            * (1 - df['discount_percentage'] / 100)
        )

    # --------------------
    # Market pressure
    # --------------------
    if (
        'view_conversion_rate' in df.columns
        and 'customer_rating' in df.columns
        and 'competitor_price' in df.columns
    ):

        df['market_pressure'] = (
            df['view_conversion_rate']
            * df['customer_rating']
            / df['competitor_price']
        )

        df['market_pressure'] = df['market_pressure'].replace(
            [np.inf, -np.inf], 0
        )

    # --------------------
    # Travel urgency
    # --------------------
    if 'time_to_departure' in df.columns:

        df['urgency_factor'] = 1 / (df['time_to_departure'] + 1)

    print(f"Final features: {len(df.columns)}")

    return df


if __name__ == "__main__":

    from data_preprocessing import preprocess_data

    df, scaler = preprocess_data()

    df = engineer_features(df)

    print("\nEngineered data shape:", df.shape)