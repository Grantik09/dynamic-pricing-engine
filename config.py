"""
Configuration settings for Dynamic Pricing Engine project
"""

import os

# Data generation settings
NUM_RECORDS = 10000
RANDOM_SEED = 42

# Model parameters
TEST_SIZE = 0.2
RANDOM_STATE = 42
N_ESTIMATORS = 50
CV_FOLDS = 5

# Directory paths
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_DIR = os.path.join(BASE_DIR, 'data')
MODELS_DIR = os.path.join(BASE_DIR, 'models')
OUTPUT_DIR = os.path.join(BASE_DIR, 'outputs')
VIZ_DIR = os.path.join(OUTPUT_DIR, 'visualizations')
REPORTS_DIR = os.path.join(OUTPUT_DIR, 'reports')

# File paths
DATA_FILE = os.path.join(DATA_DIR, 'pricing_data.csv')
MODELS_FILE = os.path.join(MODELS_DIR, 'trained_models.pkl')
PREDICTIONS_FILE = os.path.join(OUTPUT_DIR, 'predictions.csv')

# Create directories if they don't exist
for directory in [DATA_DIR, MODELS_DIR, OUTPUT_DIR, VIZ_DIR, REPORTS_DIR]:
    os.makedirs(directory, exist_ok=True)

# Product categories
CATEGORIES = ['Electronics', 'Clothing', 'Home & Garden', 'Sports', 'Books']

# Seasons
SEASONS = ['Spring', 'Summer', 'Fall', 'Winter']

# Days of week
DAYS_OF_WEEK = ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday']

# XGBoost parameters
XGBOOST_PARAMS = {
    'max_depth': 6,
    'learning_rate': 0.1,
    'n_estimators': 100,
    'subsample': 0.8,
    'colsample_bytree': 0.8,
    'random_state': RANDOM_STATE
}

# Random Forest parameters
RF_PARAMS = {
    'n_estimators': N_ESTIMATORS,
    'max_depth': 15,
    'min_samples_split': 5,
    'min_samples_leaf': 2,
    'random_state': RANDOM_STATE,
    'n_jobs': -1
}

# Gradient Boosting parameters
GB_PARAMS = {
    'n_estimators': N_ESTIMATORS,
    'learning_rate': 0.1,
    'max_depth': 5,
    'min_samples_split': 5,
    'min_samples_leaf': 2,
    'random_state': RANDOM_STATE
}
