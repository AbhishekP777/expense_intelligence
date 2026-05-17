import pandas as pd
import numpy as np
from sklearn.linear_model import LinearRegression
import os

def prepare_monthly_data(df):
    """Aggregates daily data into monthly totals for the ML model."""
    # Create a new column representing just the Year and Month (e.g., '2023-01')
    df['YearMonth'] = df['Date'].dt.to_period('M')
    
    # Group by this new column to get total spend per month
    monthly_data = df.groupby('YearMonth')['Amount'].sum().reset_index()
    
    # Machine Learning models can't read dates easily. 
    # We create a numerical 'Month_Index' (0, 1, 2, 3...) to represent the passage of time.
    monthly_data['Month_Index'] = np.arange(len(monthly_data))
    
    return monthly_data

def predict_next_month(monthly_data):
    """Trains a Linear Regression model to predict next month's expenses."""
    # We need at least a few months of data to make a reasonable guess
    if len(monthly_data) < 3:
        return None 

    # 1. Define our Features (X) and Target (y)
    # X must be a 2D array (DataFrame), hence the double brackets
    X = monthly_data[['Month_Index']] 
    y = monthly_data['Amount']

    # 2. Initialize and Train the Model
    model = LinearRegression()
    model.fit(X, y) # The model is learning the trend line here

    # 3. Predict the Future
    # If we have 12 months (indices 0 to 11), the next month is index 12
    next_month_index = pd.DataFrame({'Month_Index': [len(monthly_data)]})
    predicted_amount = model.predict(next_month_index)[0]

    return round(predicted_amount, 2)

# Terminal Testing Block
if __name__ == "__main__":
    print("Testing ML Engine...")
    try:
        # Import our analytics engine to grab the data safely
        from analytics import load_data 
        df = load_data()
        
        monthly_df = prepare_monthly_data(df)
        print(f"✅ Prepared {len(monthly_df)} months of historical data.")
        
        prediction = predict_next_month(monthly_df)
        print(f"🔮 AI Prediction: You are projected to spend ${prediction} next month.")
        
    except Exception as e:
        print(f"❌ Error: {e}")