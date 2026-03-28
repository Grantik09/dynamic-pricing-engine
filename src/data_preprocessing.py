"""
Data preprocessing and cleaning module
"""

import pandas as pd
import numpy as np
from sklearn.preprocessing import StandardScaler, LabelEncoder
from config import DATA_FILE

def load_data(filepath=DATA_FILE):
    """Load dataset from CSV"""
    print(f"\n========== DATA LOADING ==========")
    df = pd.read_csv(filepath)
    print(f"✓ Loaded {len(df):,} records")
    return df

def handle_missing_values(df):
    """Handle missing values"""
    print(f"\n========== HANDLING MISSING VALUES ==========")
    missing_before = df.isnull().sum().sum()
    
    # Fill numerical missing values with median
    numerical_cols = df.select_dtypes(include=[np.number]).columns
    for col in numerical_cols:
        if df[col].isnull().any():
            df[col].fillna(df[col].median(), inplace=True)
    
    # Fill categorical missing values with mode
    categorical_cols = df.select_dtypes(include=['object']).columns
    for col in categorical_cols:
        if df[col].isnull().any():
            df[col].fillna(df[col].mode()[0], inplace=True)
    
    missing_after = df.isnull().sum().sum()
    print(f"✓ Missing values: {missing_before} → {missing_after}")
    
    return df

def remove_duplicates(df):
    """Remove duplicate records"""
    print(f"\n========== REMOVING DUPLICATES ==========")
    duplicates_before = len(df)
    df = df.drop_duplicates()
    duplicates_after = len(df)
    removed = duplicates_before - duplicates_after
    print(f"✓ Removed {removed} duplicate records")
    
    return df

def encode_categorical_variables(df, label_encoders=None):
    """
    Encode categorical variables
    
    Parameters:
    -----------
    df : pandas.DataFrame
        Input dataframe
    label_encoders : dict
        Pre-fit label encoders (for test data)
    
    Returns:
    --------
    df : pandas.DataFrame
        Dataframe with encoded variables
    label_encoders : dict
        Fitted label encoders
    """
    print(f"\n========== ENCODING CATEGORICAL VARIABLES ==========")
    
    categorical_cols = ['product_category', 'demand_level', 'season', 'day_of_week']
    
    if label_encoders is None:
        label_encoders = {}
        
        # One-Hot Encoding for categorical variables
        df = pd.get_dummies(df, columns=categorical_cols, drop_first=True)
        print(f"✓ Applied One-Hot Encoding to categorical variables")
        print(f"  Total features after encoding: {len(df.columns)}")
    else:
        # Use existing encoders for test data
        df = pd.get_dummies(df, columns=categorical_cols, drop_first=True)
    
    return df, label_encoders

def detect_outliers(df, threshold=3):
    """Detect outliers using Z-score"""
    print(f"\n========== DETECTING OUTLIERS ==========")
    
    numerical_cols = df.select_dtypes(include=[np.number]).columns
    outliers_count = 0
    
    for col in numerical_cols:
        z_scores = np.abs((df[col] - df[col].mean()) / df[col].std())
        outliers = (z_scores > threshold).sum()
        if outliers > 0:
            print(f"  {col}: {outliers} outliers detected")
            outliers_count += outliers
    
    print(f"✓ Total outliers detected: {outliers_count}")
    
    return df

def scale_numerical_features(df, scaler=None):
    """Scale numerical features"""
    print(f"\n========== SCALING FEATURES ==========")
    
    numerical_cols = df.select_dtypes(include=[np.number]).columns
    
    if scaler is None:
        scaler = StandardScaler()
        df[numerical_cols] = scaler.fit_transform(df[numerical_cols])
        print(f"✓ Scaled {len(numerical_cols)} numerical features")
    else:
        df[numerical_cols] = scaler.transform(df[numerical_cols])
        print(f"✓ Applied existing scaler to features")
    
    return df, scaler

def preprocess_data(df=None, scaler=None):
    """
    Complete preprocessing pipeline
    
    Parameters:
    -----------
    df : pandas.DataFrame
        Input dataframe (loads from file if None)
    scaler : sklearn scaler
        Pre-fit scaler (for test data)
    
    Returns:
    --------
    df : pandas.DataFrame
        Preprocessed dataframe
    scaler : sklearn scaler
        Fitted scaler
    """
    print("\n" + "="*50)
    print("DATA PREPROCESSING PIPELINE")
    print("="*50)
    
    if df is None:
        df = load_data()
    
    df = handle_missing_values(df)
    df = remove_duplicates(df)
    df, _ = encode_categorical_variables(df)
    df = detect_outliers(df)
    df, scaler = scale_numerical_features(df, scaler)
    
    print(f"\n✓ Preprocessing complete!")
    print(f"  Final shape: {df.shape}")
    
    return df, scaler

if __name__ == "__main__":
    df, scaler = preprocess_data()
    print("\nPreprocessed data shape:", df.shape)
