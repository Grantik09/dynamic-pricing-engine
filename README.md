# Dynamic Pricing Engine

A machine learning system that adjusts product prices based on demand, competition, and market conditions.

## Quick Start (3 Commands)

```bash
# 1. Install dependencies
pip install -r requirements.txt

# 2. Run everything
python main.py

# 3. Check outputs/ folder for results
```

## Project Structure

```
├── README.md                    # This file
├── requirements.txt             # Dependencies
├── config.py                    # Configuration
├── main.py                      # Run this to start
├── src/
│   ├── data_generation.py       # Generate data
│   ├── data_preprocessing.py    # Clean data
│   ├── exploratory_analysis.py  # EDA & charts
│   ├── feature_engineering.py   # Create features
│   ├── model_training.py        # Train models
│   ├── model_evaluation.py      # Evaluate
│   ├── pricing_engine.py        # Pricing logic
│   └── visualization.py         # Charts
├── data/                        # Generated data
├── models/                      # Trained models
└── outputs/                     # Results & charts
```

## Installation & Setup

### Prerequisites
- Python 3.8+

### Step 1: Install Dependencies
```bash
pip install -r requirements.txt
```

### Step 2: Optional - Create Virtual Environment
```bash
# Windows
python -m venv venv
venv\Scripts\activate

# macOS/Linux
python3 -m venv venv
source venv/bin/activate
```

## Running the Project

**Run everything:**
```bash
python main.py
```

This will:
- Generate 10,000 synthetic pricing records
- Preprocess and clean the data
- Perform exploratory analysis (8 charts)
- Create 23 new features
- Train 4 ML models (Linear, Random Forest, Gradient Boosting, XGBoost)
- Evaluate and compare models
- Generate visualizations
- Make price predictions

## What It Does

1. **Data Generation** - Creates 10,000 realistic pricing records
2. **Data Preprocessing** - Cleans, encodes, and scales data
3. **EDA** - Generates 8 exploratory visualizations
4. **Feature Engineering** - Creates 23 predictive features
5. **Model Training** - Trains 4 different ML models
6. **Model Evaluation** - Compares performance (RMSE, MAE, R² score)
7. **Pricing Engine** - Recommends optimal prices based on market conditions
8. **Output** - Generates charts and predictions in `outputs/` folder

## Dependencies

All packages are in `requirements.txt`:
- pandas, numpy, matplotlib, seaborn, scikit-learn, plotly, xgboost, joblib

## Output Files

After running `python main.py`, you'll get:
- `data/pricing_data.csv` - Generated dataset
- `models/trained_models.pkl` - Trained ML models
- `outputs/visualizations/` - 8 PNG charts
- `outputs/reports/` - Model metrics and insights
- `outputs/predictions.csv` - Price predictions

## Configuration

Edit `config.py` to change:
- `NUM_RECORDS` - Number of records to generate
- `TEST_SIZE` - Train/test split ratio
- Data/model/output paths
