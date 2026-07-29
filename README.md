# 💡 Expense Intelligence System

An end-to-end, interactive personal finance dashboard that goes beyond simple expense tracking. This project implements a full data pipeline, Machine Learning forecasting, and dynamic prescriptive financial advice using a modular, enterprise-style architecture.

**[🔴 Live Demo: View the Dashboard Here]** https://expenseintelligence-kgg3rhmplm69npmzychg6m.streamlit.app/

---

## 🚀 Key Features: The Four Stages of Analytics

This system demonstrates a complete Data Science workflow by implementing the four core stages of analytics:

1. **Descriptive Analytics (What happened?):** - Dynamic, interactive UI powered by Streamlit and Plotly.
   - Top-level KPI metric cards and category distribution donut charts.
   - Time-series line charts for tracking daily spending trends.
   - Real-time recalculation based on multi-select categorical and date filtering.

2. **Diagnostic Analytics (Why did it happen?):**
   - Rule-based **Intelligence Feed** that automatically flags historical financial anomalies (e.g., unexpected expenses over $500).
   - Isolates out-of-the-ordinary spending into a clean, interactive data table for user review.

3. **Predictive Analytics (What will happen?):**
   - Integrated **Machine Learning Forecasting** using Scikit-Learn.
   - Aggregates historical daily data into mathematical monthly indices to train a Linear Regression model.
   - Projects the user's expected financial footprint for the upcoming month based on historical trajectory.

4. **Prescriptive Analytics (What should we do?):**
   - A logic-based **Financial Advisor** engine.
   - Compares the ML prediction against historical averages.
   - Dynamically differentiates between *controllable* expenses (e.g., Groceries, Entertainment) and *uncontrollable* emergencies to provide highly specific, actionable budget advice and risk management strategies.

---

## 🛠️ Tech Stack

- **Language:** Python 3.x
- **Frontend & App Framework:** Streamlit
- **Data Manipulation & Analysis:** Pandas, NumPy
- **Interactive Visualization:** Plotly Express
- **Machine Learning:** Scikit-Learn (Linear Regression)
- **Deployment:** Streamlit Community Cloud

---

## 🏗️ Project Architecture (Separation of Concerns)

To maintain clean, scalable, and debuggable code, the system is strictly modularized, keeping the UI layer completely separate from the data and logic layers.

```text
expense_intelligence/
│
├── data/                  # Contains the generated synthetic dataset
├── src/                   # Core backend logic
│   ├── data_generator.py  # Custom data engineering script (injects seasonal patterns & anomalies)
│   ├── analytics.py       # Data processing, KPI calculations, and prescriptive logic
│   ├── ml_models.py       # Scikit-learn feature engineering and forecasting engine
│   └── components.py      # Reusable UI elements and chart rendering functions
├── app.py                 # Main Streamlit controller routing data to UI components
└── requirements.txt       # Frozen dependencies for cloud deployment
