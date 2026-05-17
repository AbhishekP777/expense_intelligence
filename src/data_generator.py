import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import random
import os

def generate_expenses(start_date='2025-01-01', days=365):
    """Generates a realistic synthetic dataset for expense intelligence."""
    
    data = []
    current_date = pd.to_datetime(start_date)

    print("Engineering synthetic financial data...")

    for i in range(days):
        date = current_date + timedelta(days=i)

        # 1. FIXED EXPENSES (Recurring baseline)
        if date.day == 1:
            data.append([date, 'Rent', 1200.00, 'Monthly Rent', True])

        if date.day == 15:
            # Utilities vary slightly month-to-month
            amount = round(random.uniform(100, 150), 2)
            data.append([date, 'Utilities', amount, 'Electricity & Water', True])

        # 2. VARIABLE EXPENSES (Behavioral patterns)
        # Groceries: Higher probability and amount on weekends (Saturday=5, Sunday=6)
        if date.weekday() >= 5:
            # Note : The random.random() function generates a float between 0.0 and 1.0.
            #  By checking if it's greater than 0.3, we create a 70% chance for the condition to be true,
            #  which simulates the increased likelihood of grocery shopping on weekends.
            if random.random() > 0.3: # 70% chance to buy groceries on a weekend
                amount = round(random.uniform(80, 200), 2)
                data.append([date, 'Groceries', amount, 'Weekend Supermarket Run', False])
        else:
            if random.random() > 0.8: # 20% chance on weekdays
                amount = round(random.uniform(20, 60), 2)
                data.append([date, 'Groceries', amount, 'Quick Weekday Top-up', False])

        # Entertainment: Dining out, coffee
        if random.random() > 0.6:
            amount = round(random.uniform(10, 80), 2)
            data.append([date, 'Entertainment', amount, 'Dining / Coffee', False])

        # 3. ANOMALIES (Crucial for our future ML integration)
        # 1% chance of a massive, unexpected expense
        if random.random() > 0.99:
            amount = round(random.uniform(500, 2000), 2)
            data.append([date, 'Unexpected', amount, 'Car Repair / Medical', False])

    # Compile into a Pandas DataFrame
    df = pd.DataFrame(data, columns=['Date', 'Category', 'Amount', 'Description', 'Is_Recurring'])
    
    # Sort chronologically just in case
    df = df.sort_values(by='Date')

    # Professional Practice: Ensure paths work regardless of where the script is run from
    # This finds the absolute path to the directory containing this script, then goes up one level to 'data'
    base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    data_dir = os.path.join(base_dir, 'data')
    os.makedirs(data_dir, exist_ok=True) 
    
    filepath = os.path.join(data_dir, 'synthetic_expenses.csv')
    df.to_csv(filepath, index=False)
    
    print(f"✅ Success! Generated {len(df)} records and saved to:\n{filepath}")

if __name__ == "__main__":
    generate_expenses()