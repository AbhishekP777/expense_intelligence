import pandas as pd
import os

def load_data():
    """Safely loads the dataset and prepares data types."""
    # Using the same trick to find the file safely
    base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    filepath = os.path.join(base_dir, 'data', 'synthetic_expenses.csv')
    
    if not os.path.exists(filepath):
        raise FileNotFoundError("Data file not found! Please run data_generator.py first.")
        
    df = pd.read_csv(filepath)
    
    # Crucial step for Data Analysts: Always cast dates to datetime objects
    df['Date'] = pd.to_datetime(df['Date']) 
    
    return df

def calculate_kpis(df):
    """Calculates top-level metrics for the dashboard."""
    total_spent = df['Amount'].sum()
    total_transactions = len(df)
    
    # Identify anomalies (e.g., transactions over $500 that aren't Rent)
    # This is a basic rule-based anomaly detection. We will upgrade this to ML later!
    anomalies = df[(df['Amount'] > 500) & (df['Category'] != 'Rent')]
    anomaly_count = len(anomalies)
    anomaly_total = anomalies['Amount'].sum()
    
    return {
        "Total Spent": round(total_spent, 2),
        "Total Transactions": total_transactions,
        "Anomaly Count": anomaly_count,
        "Anomaly Total": round(anomaly_total, 2)
    }

def generate_smart_recommendations(df, predicted_spend):
    """Generates prescriptive financial advice based on the AI prediction."""
    recommendations = []
    
    if predicted_spend is None or df.empty:
        return ["Not enough data to generate recommendations."]

    # 1. Calculate historical average monthly spend
    monthly_avg = df.groupby(df['Date'].dt.to_period('M'))['Amount'].sum().mean()
    
    # 2. Budget Alert Logic
    if predicted_spend > monthly_avg:
        percent_increase = ((predicted_spend - monthly_avg) / monthly_avg) * 100
        recommendations.append(f"⚠️ **Budget Alert:** Your projected spend is {percent_increase:.1f}% higher than your historical average of ${monthly_avg:,.2f}.")
        
        # --- THE FIX: Isolate controllable expenses ---
        # We use a tilde (~) to say "NOT in this list"
        controllable_expenses = df[~df['Category'].isin(['Rent', 'Unexpected'])]
        
        if not controllable_expenses.empty:
            top_drain = controllable_expenses.groupby('Category')['Amount'].sum().idxmax()
            recommendations.append(f"💡 **Action Item:** Your biggest controllable expense is **{top_drain}**. Consider reducing spend here to balance your budget.")
        
        # --- THE ENHANCEMENT: Specific advice for emergencies ---
        unexpected_spend = df[df['Category'] == 'Unexpected']['Amount'].sum()
        if unexpected_spend > 0:
            recommendations.append("🛡️ **Risk Management:** We noticed 'Unexpected' emergencies in your financial history. Ensure you are maintaining a Liquid Emergency Fund to cover these spikes.")
            
    else:
        percent_decrease = ((monthly_avg - predicted_spend) / monthly_avg) * 100
        recommendations.append(f"✅ **On Track:** Your projected spend is {percent_decrease:.1f}% lower than your historical average. Great job!")
        recommendations.append("💡 **Action Item:** Consider moving the projected surplus into a high-yield savings account or investments.")

    return recommendations

# This block allows us to test the file directly without running Streamlit
if __name__ == "__main__":
    print("Testing Analytics Engine...")
    try:
        df = load_data()
        print(f"✅ Successfully loaded {len(df)} rows.")
        
        kpis = calculate_kpis(df)
        print("\n--- Key Performance Indicators ---")
        for key, value in kpis.items():
            print(f"{key}: {value}")
            
    except Exception as e:
        print(f"❌ Error: {e}")