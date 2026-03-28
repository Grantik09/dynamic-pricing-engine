"""
Dynamic Pricing Engine - Business logic for price recommendations
"""

import pandas as pd
import numpy as np
import joblib
from config import MODELS_FILE

class DynamicPricingEngine:
    """
    Dynamic pricing engine that adjusts prices based on multiple factors
    """
    
    def __init__(self, models_file=MODELS_FILE):
        """Initialize pricing engine with trained models"""
        self.model_data = joblib.load(models_file)
        self.best_model = self.model_data['models']['XGBoost']  # Use best model
        self.X_train = self.model_data['X_train']
        
    def calculate_price_multiplier(self, demand_level, competitor_price, stock_level, 
                                   base_price, season, customer_rating):
        """
        Calculate dynamic price multiplier based on business rules
        
        Parameters:
        -----------
        demand_level : str
            'Low', 'Medium', or 'High'
        competitor_price : float
            Competitor's current price
        stock_level : int
            Available stock quantity
        base_price : float
            Original base price
        season : str
            Current season
        customer_rating : float
            Customer satisfaction rating (2-5)
        
        Returns:
        --------
        float : Multiplier for base price
        """
        multiplier = 1.0
        
        # Demand-based multiplier
        demand_multipliers = {
            'Low': 0.85,      # Reduce price for low demand
            'Medium': 1.0,    # Keep base price
            'High': 1.15      # Increase price for high demand
        }
        multiplier *= demand_multipliers.get(demand_level, 1.0)
        
        # Stock availability multiplier
        if stock_level < 10:
            multiplier *= 1.20  # High scarcity premium
        elif stock_level < 50:
            multiplier *= 1.10  # Medium scarcity premium
        elif stock_level > 200:
            multiplier *= 0.95  # Excess inventory discount
        
        # Competitor price multiplier
        price_gap = competitor_price - base_price
        if price_gap > 0:
            multiplier *= 1.05  # Competitor pricing premium
        elif price_gap < -50:
            multiplier *= 0.90  # Need to match lower competitor price
        
        # Seasonal multiplier
        seasonal_multipliers = {
            'Spring': 1.0,
            'Summer': 1.20,   # Peak season
            'Fall': 0.95,
            'Winter': 1.10
        }
        multiplier *= seasonal_multipliers.get(season, 1.0)
        
        # Rating multiplier
        if customer_rating >= 4.5:
            multiplier *= 1.10  # Premium for excellent ratings
        elif customer_rating >= 4.0:
            multiplier *= 1.05
        elif customer_rating < 2.5:
            multiplier *= 0.90  # Discount for poor ratings
        
        return multiplier
    
    def recommend_price(self, demand_level, competitor_price, stock_level, 
                       base_price, season, customer_rating, use_ml=True):
        """
        Recommend optimal price using either business rules or ML model
        
        Parameters:
        -----------
        demand_level : str
            'Low', 'Medium', or 'High'
        competitor_price : float
            Competitor price
        stock_level : int
            Available stock
        base_price : float
            Base price
        season : str
            Current season
        customer_rating : float
            Customer rating
        use_ml : bool
            Use ML model (True) or business rules (False)
        
        Returns:
        --------
        dict : Recommendation details
        """
        if use_ml:
            return self._predict_with_ml(demand_level, competitor_price, stock_level,
                                        base_price, season, customer_rating)
        else:
            return self._calculate_with_rules(demand_level, competitor_price, stock_level,
                                             base_price, season, customer_rating)
    
    def _calculate_with_rules(self, demand_level, competitor_price, stock_level,
                             base_price, season, customer_rating):
        """Calculate price using business rules"""
        multiplier = self.calculate_price_multiplier(
            demand_level, competitor_price, stock_level, base_price, season, customer_rating
        )
        recommended_price = base_price * multiplier
        
        # Cap prices within reasonable bounds
        recommended_price = max(base_price * 0.5, min(recommended_price, base_price * 2.0))
        
        return {
            'method': 'Business Rules',
            'base_price': base_price,
            'recommended_price': round(recommended_price, 2),
            'multiplier': round(multiplier, 3),
            'price_change_percent': round((multiplier - 1) * 100, 2)
        }
    
    def _predict_with_ml(self, demand_level, competitor_price, stock_level,
                        base_price, season, customer_rating):
        """Predict price using ML model"""
        # Create feature vector matching the training features
        feature_dict = {
            'base_price': base_price,
            'competitor_price': competitor_price,
            'stock_level': stock_level,
            'customer_rating': customer_rating,
            'number_of_views': 1000,  # Default values
            'number_of_purchases': 50,
            'discount_percentage': 0,
            'time_to_departure': 100,
            'holiday_flag': 0,
        }
        
        # Encode categorical variables
        season_mapping = {'Spring': 0, 'Summer': 1, 'Fall': 2, 'Winter': 3}
        demand_mapping = {'Low': 0, 'Medium': 1, 'High': 2}
        
        feature_dict['season_encoded'] = season_mapping.get(season, 0)
        feature_dict['demand_encoded'] = demand_mapping.get(demand_level, 0)
        
        # One-hot encode
        categories = ['Electronics', 'Clothing', 'Home & Garden', 'Sports']
        for cat in categories:
            feature_dict[f'product_category_{cat}'] = 0
        feature_dict['product_category_Electronics'] = 1  # Default
        
        # Match training features
        # Create dataframe
        X_features = pd.DataFrame([feature_dict])
        
        # Add missing columns
        for col in self.X_train.columns:
            if col not in X_features.columns:
                X_features[col] = 0
        
        # Match order with training data
        X_features = X_features[self.X_train.columns]
        # Predict
        predicted_price = self.best_model.predict(X_features)[0]
        # ML prediction
        ml_price = self.best_model.predict(X_features)[0]
        
        # Business rule multiplier
        rule_multiplier = self.calculate_price_multiplier(
            demand_level,
            competitor_price,
            stock_level,
            base_price,
            season,
            customer_rating
        )
        
        rule_price = base_price * rule_multiplier
        
        # Combine ML + business rules
        predicted_price = (ml_price * 0.6) + (rule_price * 0.4)
        
        # Dynamic bounds
        min_price = base_price * 0.5
        max_price = base_price * 1.5
        
        predicted_price = max(min_price, min(predicted_price, max_price))
        
        base_multiplier = self.calculate_price_multiplier(
            demand_level, competitor_price, stock_level, base_price, season, customer_rating
        )
        
        return {
            'method': 'ML Model (XGBoost)',
            'base_price': base_price,
            'recommended_price': round(predicted_price, 2),
            'multiplier': round(predicted_price / base_price, 3),
            'price_change_percent': round(((predicted_price / base_price) - 1) * 100, 2)
        }

def test_pricing_engine():
    """Test pricing engine with sample cases"""
    print(f"\n========== DYNAMIC PRICING ENGINE ==========")
    
    # Load engine
    engine = DynamicPricingEngine()
    
    # Test cases
    test_cases = [
        {
            'name': 'High Demand, Low Stock',
            'demand_level': 'High',
            'competitor_price': 250.0,
            'stock_level': 5,
            'base_price': 200.0,
            'season': 'Summer',
            'customer_rating': 4.5
        },
        {
            'name': 'Low Demand, High Stock',
            'demand_level': 'Low',
            'competitor_price': 150.0,
            'stock_level': 300,
            'base_price': 200.0,
            'season': 'Winter',
            'customer_rating': 3.2
        },
        {
            'name': 'Medium Demand, Standard Conditions',
            'demand_level': 'Medium',
            'competitor_price': 195.0,
            'stock_level': 100,
            'base_price': 200.0,
            'season': 'Fall',
            'customer_rating': 4.0
        }
    ]
    
    print(f"\nTesting pricing recommendations:\n")
    
    for i, test_case in enumerate(test_cases, 1):

        print(f"Test Case {i}: {test_case['name']}")
        print(f"  Base Price: ${test_case['base_price']}")
        print(f"  Demand: {test_case['demand_level']}")
        print(f"  Stock Level: {test_case['stock_level']} units")
        print(f"  Competitor Price: ${test_case['competitor_price']}")
        print(f"  Season: {test_case['season']}")
        print(f"  Customer Rating: {test_case['customer_rating']}/5")

        # Remove 'name' before passing
        case_data = test_case.copy()
        case_data.pop("name", None)

        rules_rec = engine.recommend_price(**case_data, use_ml=False)
        ml_rec = engine.recommend_price(**case_data, use_ml=True)

        print(f"\n  Business Rules Recommendation:")
        print(f"    Recommended Price: ${rules_rec['recommended_price']}")
        print(f"    Price Change: {rules_rec['price_change_percent']:+.1f}%")

        print(f"\n  ML Model Recommendation:")
        print(f"    Recommended Price: ${ml_rec['recommended_price']}")
        print(f"    Price Change: {ml_rec['price_change_percent']:+.1f}%")

        print()

if __name__ == "__main__":
    test_pricing_engine()
