import streamlit as st
import pandas as pd
from src import analytics, components, ml_models # Add ml_models here!

st.set_page_config(page_title="Expense Intelligence", page_icon="💡", layout="wide")

st.title("💡 Expense Intelligence System")
st.markdown("---")

def main():
    # 1. Load Data
    try:
        df = analytics.load_data()
    except Exception as e:
        st.error(f"System Error: {e}")
        st.info("Hint: Make sure you ran `python src/data_generator.py` to create the dataset.")
        return 

    # 2. Sidebar Filtering
    st.sidebar.header("🔍 Filter Your Data")
    
    min_date, max_date = df['Date'].min().date(), df['Date'].max().date()
    date_range = st.sidebar.date_input("Select Date Range", value=(min_date, max_date), min_value=min_date, max_value=max_date)
    
    all_categories = df['Category'].unique().tolist()
    selected_categories = st.sidebar.multiselect("Select Categories", options=all_categories, default=all_categories)
    
    if len(date_range) == 2:
        start_date, end_date = pd.to_datetime(date_range[0]), pd.to_datetime(date_range[1])
        mask = (df['Date'] >= start_date) & (df['Date'] <= end_date) & (df['Category'].isin(selected_categories))
        filtered_df = df.loc[mask]
    else:
        st.warning("Please select a complete date range (Start and End).")
        st.stop() 

    if filtered_df.empty:
        st.warning("No data available for these filters. Please select at least one category.")
        st.stop() 

    # 3. The Presentation Layer (Look how clean this is!)
    st.subheader("Top-Level Financial Insights")
    kpis = analytics.calculate_kpis(filtered_df) 
    components.display_kpi_cards(kpis)
        
    st.markdown("---")
    st.subheader("Spending Distribution")
    components.display_spending_donut(filtered_df)
    
    st.markdown("---")
    st.subheader("📈 Time-Series Spending Trend")
    components.display_trend_line(filtered_df)

    st.markdown("---")
    st.subheader("🚨 Intelligence Feed: Detected Anomalies")
    components.display_intelligence_feed(filtered_df)

    # ==========================================
    # Checkpoint 9 - AI Forecasting Integration
    # ==========================================
    st.markdown("---")
    st.subheader("🔮 Predictive Analytics")
    
    # 1. Prepare the data using a copy so we don't accidentally alter the dashboard's main dataframe
    monthly_df = ml_models.prepare_monthly_data(filtered_df.copy())
    
    # 2. Get the prediction
    prediction = ml_models.predict_next_month(monthly_df)
    
    # 3. Send it to the UI component
    components.display_ai_forecast(prediction)

    # 4. Generate and display smart recommendations
    recommendations = analytics.generate_smart_recommendations(filtered_df, prediction)
    components.display_recommendations(recommendations)

if __name__ == "__main__":
    main()
    