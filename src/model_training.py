"""
Model training module for building ML models
"""

import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split, cross_val_score
from sklearn.linear_model import LinearRegression
from sklearn.ensemble import RandomForestRegressor, GradientBoostingRegressor
from xgboost import XGBRegressor
import joblib
from config import TEST_SIZE, RANDOM_STATE, MODELS_FILE, RF_PARAMS, GB_PARAMS, XGBOOST_PARAMS

def prepare_train_test_data(df, target_col='current_price'):
    """
    Prepare training and test data
    
    Parameters:
    -----------
    df : pandas.DataFrame
        Preprocessed dataframe
    target_col : str
        Target variable column name
    
    Returns:
    --------
    X_train, X_test, y_train, y_test : arrays
        Train and test features and targets
    """
    print(f"\n========== PREPARING DATA SPLIT ==========")
    
    X = df.drop(columns=[target_col])
    y = df[target_col]
    
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=TEST_SIZE, random_state=RANDOM_STATE
    )
    
    print(f"✓ Training set: {len(X_train):,} samples")
    print(f"✓ Test set: {len(X_test):,} samples")
    print(f"✓ Features: {X_train.shape[1]}")
    
    return X_train, X_test, y_train, y_test

def train_linear_regression(X_train, y_train, X_test, y_test):
    """Train Linear Regression model"""
    print("\n  Training Linear Regression...")
    
    model = LinearRegression()
    model.fit(X_train, y_train)
    
    train_score = model.score(X_train, y_train)
    test_score = model.score(X_test, y_test)
    
    print(f"    Train R²: {train_score:.4f}")
    print(f"    Test R²: {test_score:.4f}")
    
    return model

def train_random_forest(X_train, y_train, X_test, y_test):
    """Train Random Forest model"""
    print("\n  Training Random Forest...")
    
    model = RandomForestRegressor(**RF_PARAMS)
    model.fit(X_train, y_train)
    
    train_score = model.score(X_train, y_train)
    test_score = model.score(X_test, y_test)
    
    print(f"    Train R²: {train_score:.4f}")
    print(f"    Test R²: {test_score:.4f}")
    
    return model

def train_gradient_boosting(X_train, y_train, X_test, y_test):
    """Train Gradient Boosting model"""
    print("\n  Training Gradient Boosting...")
    
    model = GradientBoostingRegressor(**GB_PARAMS)
    model.fit(X_train, y_train)
    
    train_score = model.score(X_train, y_train)
    test_score = model.score(X_test, y_test)
    
    print(f"    Train R²: {train_score:.4f}")
    print(f"    Test R²: {test_score:.4f}")
    
    return model

def train_xgboost(X_train, y_train, X_test, y_test):
    """Train XGBoost model"""
    print("\n  Training XGBoost...")
    
    model = XGBRegressor(**XGBOOST_PARAMS)
    model.fit(X_train, y_train)
    
    train_score = model.score(X_train, y_train)
    test_score = model.score(X_test, y_test)
    
    print(f"    Train R²: {train_score:.4f}")
    print(f"    Test R²: {test_score:.4f}")
    
    return model

def train_all_models(df):
    """
    Train all models
    
    Parameters:
    -----------
    df : pandas.DataFrame
        Preprocessed dataframe with engineered features
    
    Returns:
    --------
    dict : Dictionary containing all trained models
    """
    print("\n" + "="*50)
    print("MODEL TRAINING")
    print("="*50)
    
    X_train, X_test, y_train, y_test = prepare_train_test_data(df)
    
    print(f"\n========== TRAINING MODELS ==========")
    
    models = {
        'Linear Regression': train_linear_regression(X_train, y_train, X_test, y_test),
        'Random Forest': train_random_forest(X_train, y_train, X_test, y_test),
        'Gradient Boosting': train_gradient_boosting(X_train, y_train, X_test, y_test),
        'XGBoost': train_xgboost(X_train, y_train, X_test, y_test),
    }
    
    # Save models
    model_data = {
        'models': models,
        'X_train': X_train,
        'X_test': X_test,
        'y_train': y_train,
        'y_test': y_test
    }
    joblib.dump(model_data, MODELS_FILE)
    print(f"\n✓ Models saved to: {MODELS_FILE}")
    
    return models, X_train, X_test, y_train, y_test

if __name__ == "__main__":
    from data_generation import generate_pricing_data
    from data_preprocessing import preprocess_data
    from feature_engineering import engineer_features
    
    df = generate_pricing_data(save_to_file=True)
    df, scaler = preprocess_data(df)
    df = engineer_features(df)
    models, X_train, X_test, y_train, y_test = train_all_models(df)
    
    print("\nModels trained successfully!")
