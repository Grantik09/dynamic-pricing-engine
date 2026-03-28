#!/usr/bin/env python3
"""
Main entry point for Dynamic Pricing Engine
Runs the complete pipeline from data generation to pricing recommendations
"""

import matplotlib
matplotlib.use("Agg")

import sys
from src.data_generation import generate_pricing_data
from src.data_preprocessing import preprocess_data
from src.exploratory_analysis import run_eda
from src.feature_engineering import engineer_features
from src.model_training import train_all_models
from src.model_evaluation import evaluate_all_models
from src.pricing_engine import test_pricing_engine
from src.visualization import (
    plot_model_comparison, 
    plot_feature_importance, 
    generate_business_insights
)

def main():
    """
    Run complete dynamic pricing engine pipeline
    """
    print("\n" + "="*70)
    print("DYNAMIC PRICING ENGINE - COMPLETE PIPELINE")
    print("="*70)
    
    try:
        print("\n[1/8] GENERATING DATASET...")
        df = generate_pricing_data()
        
        print("\n[2/8] EXPLORING DATA...")
        run_eda(df)
        
        print("\n[3/8] PREPROCESSING DATA...")
        df_processed, scaler = preprocess_data(df)
        
        print("\n[4/8] ENGINEERING FEATURES...")
        df_engineered = engineer_features(df_processed)
        
        print("\n[5/8] TRAINING MODELS...")
        models, X_train, X_test, y_train, y_test = train_all_models(df_engineered)
        
        print("\n[6/8] EVALUATING MODELS...")
        comparison_df, feature_importance_df, models, X_test, y_test = evaluate_all_models()
        
        print("\n[7/8] GENERATING VISUALIZATIONS...")
        plot_model_comparison(comparison_df)
        plot_feature_importance(feature_importance_df)
        
        print("\n[8/8] TESTING PRICING ENGINE...")
        test_pricing_engine()
        
        print("\nGenerating business insights...")
        generate_business_insights(df, comparison_df, feature_importance_df)
        
        print("\n" + "="*70)
        print("PIPELINE COMPLETED SUCCESSFULLY!")
        print("="*70)
        print("\nOutput Files Generated:")
        print("  - data/pricing_data.csv")
        print("  - models/trained_models.pkl")
        print("  - outputs/visualizations/ (12 charts)")
        print("  - outputs/reports/")
        print("\nNext Steps:")
        print("  1. Review generated visualizations in outputs/visualizations/")
        print("  2. Check business insights in outputs/reports/business_insights.txt")
        print("  3. Integrate the pricing engine into your application")
        print("  4. Monitor model performance and retrain regularly")
        print("\n" + "="*70 + "\n")
        
        return 0
        
    except Exception as e:
        print(f"\n❌ ERROR: {str(e)}")
        import traceback
        traceback.print_exc()
        return 1

if __name__ == "__main__":
    exit_code = main()
    sys.exit(exit_code)