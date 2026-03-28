"""
Model evaluation and comparison module
"""

import pandas as pd
import numpy as np
from sklearn.metrics import mean_squared_error, mean_absolute_error, r2_score
from sklearn.model_selection import cross_val_score
import joblib
from config import MODELS_FILE, REPORTS_DIR
import os

def calculate_metrics(y_true, y_pred):
    """Calculate evaluation metrics"""
    rmse = np.sqrt(mean_squared_error(y_true, y_pred))
    mae = mean_absolute_error(y_true, y_pred)
    r2 = r2_score(y_true, y_pred)
    
    return {
        'RMSE': rmse,
        'MAE': mae,
        'R² Score': r2
    }

def evaluate_models(models, X_train, X_test, y_train, y_test):
    """
    Evaluate all models
    
    Parameters:
    -----------
    models : dict
        Dictionary of trained models
    X_train, X_test, y_train, y_test : arrays
        Training and test data
    
    Returns:
    --------
    pandas.DataFrame
        Model performance comparison
    """
    print(f"\n========== MODEL EVALUATION ==========")
    
    results = []
    
    for model_name, model in models.items():
        print(f"\nEvaluating {model_name}...")
        
        # Training metrics
        y_train_pred = model.predict(X_train)
        train_metrics = calculate_metrics(y_train, y_train_pred)
        
        # Test metrics
        y_test_pred = model.predict(X_test)
        test_metrics = calculate_metrics(y_test, y_test_pred)
        
        # Cross-validation
        cv_scores = cross_val_score(model, X_train, y_train, cv=5, scoring='r2')
        
        results.append({
            'Model': model_name,
            'Train RMSE': train_metrics['RMSE'],
            'Test RMSE': test_metrics['RMSE'],
            'Train MAE': train_metrics['MAE'],
            'Test MAE': test_metrics['MAE'],
            'Train R²': train_metrics['R² Score'],
            'Test R²': test_metrics['R² Score'],
            'CV Mean R²': cv_scores.mean(),
            'CV Std R²': cv_scores.std()
        })
        
        print(f"  Train RMSE: {train_metrics['RMSE']:.2f}")
        print(f"  Test RMSE: {test_metrics['RMSE']:.2f}")
        print(f"  Test R²: {test_metrics['R² Score']:.4f}")
        print(f"  CV R² (mean±std): {cv_scores.mean():.4f}±{cv_scores.std():.4f}")
    
    # Create comparison dataframe
    comparison_df = pd.DataFrame(results)
    comparison_df = comparison_df.sort_values('Test R²', ascending=False).reset_index(drop=True)
    
    print(f"\n========== MODEL COMPARISON ==========")
    print(comparison_df.to_string(index=False))
    
    # Save to file
    report_file = os.path.join(REPORTS_DIR, 'model_performance.txt')
    with open(report_file, "w") as f:
        for _, row in comparison_df.iterrows():
            model_name = row["Model"]
            rmse = row["Test RMSE"]
            mae = row["Test MAE"]
            r2 = row["Test R²"]
    
            f.write(f"{model_name}: RMSE={rmse:.2f} MAE={mae:.2f} R2={r2:.4f}\n")
    
        
        print(f"\n✓ Report saved to: {report_file}")
    
    return comparison_df

def get_feature_importance(models, feature_names):
    """
    Get feature importance from tree-based models
    
    Parameters:
    -----------
    models : dict
        Dictionary of trained models
    feature_names : list
        List of feature names
    
    Returns:
    --------
    pandas.DataFrame
        Feature importance comparison
    """
    print(f"\n========== FEATURE IMPORTANCE ==========")
    
    # Get importance from best tree-based model (XGBoost)
    xgboost_model = models.get('XGBoost')
    if xgboost_model is None:
        print("XGBoost model not found")
        return None
    
    importances = xgboost_model.feature_importances_
    feature_importance_df = pd.DataFrame({
        'Feature': feature_names,
        'Importance': importances
    }).sort_values('Importance', ascending=False).reset_index(drop=True)
    
    print("\nTop 15 Important Features:")
    print(feature_importance_df.head(15).to_string(index=False))
    
    return feature_importance_df

def evaluate_all_models():
    """Load saved models and evaluate them"""
    print("\n" + "="*50)
    print("MODEL EVALUATION")
    print("="*50)
    
    # Load saved model data
    model_data = joblib.load(MODELS_FILE)
    models = model_data['models']
    X_train = model_data['X_train']
    X_test = model_data['X_test']
    y_train = model_data['y_train']
    y_test = model_data['y_test']
    
    # Evaluate models
    comparison_df = evaluate_models(models, X_train, X_test, y_train, y_test)
    
    # Get feature importance
    feature_names = X_train.columns.tolist()
    feature_importance_df = get_feature_importance(models, feature_names)
    
    return comparison_df, feature_importance_df, models, X_test, y_test

if __name__ == "__main__":
    comparison_df, feature_importance_df, models, X_test, y_test = evaluate_all_models()
