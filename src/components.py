import streamlit as st
import plotly.express as px

def display_kpi_cards(kpis):
    """Renders the top-level metric cards."""
    col1, col2, col3, col4 = st.columns(4)
    with col1:
        st.metric("Total Spent", f"${kpis['Total Spent']:,.2f}")
    with col2:
        st.metric("Transactions", kpis['Total Transactions'])
    with col3:
        st.metric("Anomalies Detected", kpis['Anomaly Count'], delta="High Alert", delta_color="inverse")
    with col4:
        st.metric("Anomaly Impact", f"${kpis['Anomaly Total']:,.2f}")

def display_spending_donut(filtered_df):
    """Renders the interactive donut chart."""
    category_spend = filtered_df.groupby('Category')['Amount'].sum().reset_index()
    fig = px.pie(category_spend, values='Amount', names='Category', hole=0.4)
    fig.update_traces(textposition='inside', textinfo='percent+label')
    st.plotly_chart(fig, use_container_width=True)

def display_trend_line(filtered_df):
    """Renders the time-series line chart."""
    daily_spend = filtered_df.groupby('Date')['Amount'].sum().reset_index()
    fig_line = px.line(daily_spend, x='Date', y='Amount', markers=True)
    fig_line.update_traces(line_color='#FF4B4B')
    st.plotly_chart(fig_line, use_container_width=True)

def display_intelligence_feed(filtered_df):
    """Renders the data table of detected anomalies."""
    anomalies_df = filtered_df[(filtered_df['Amount'] > 500) & (filtered_df['Category'] != 'Rent')]
    
    if not anomalies_df.empty:
        st.info("The system flagged the following unusually high transactions for review:")
        st.dataframe(
            anomalies_df[['Date', 'Category', 'Description', 'Amount']].sort_values(by='Date', ascending=False),
            use_container_width=True,
            hide_index=True
        )
    else:
        st.success("No anomalies detected in this date range! Expenses are looking standard.")


def display_ai_forecast(prediction):
    """Renders the AI prediction for next month."""
    if prediction is not None:
        # st.success creates a nice green highlight box
        st.success("🤖 **AI Financial Forecast Active**")
        st.write("Based on your historical spending trajectory, our Machine Learning model predicts your expenses for next month:")
        
        # Display the prediction as a massive, standalone metric
        st.metric(label="Projected Next Month Spend", value=f"${prediction:,.2f}")
        st.caption("Model used: Linear Regression trained on monthly aggregates.")
    else:
        # Graceful error handling if the user filters to less than 3 months of data
        st.warning("🤖 AI Forecast Unavailable: Please select a date range spanning at least 3 months for the model to detect a reliable trend.")

def display_recommendations(recommendations):
    """Renders the smart recommendations list."""
    st.markdown("### 🧠 Smart Recommendations")
    for rec in recommendations:
        st.markdown(rec)

