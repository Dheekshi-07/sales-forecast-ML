Sales Forecast ML

Machine Learning-based Sales Forecasting Dashboard using Python and Streamlit



Project Overview

This project is an **industry-oriented sales forecasting system** that predicts daily sales using historical data.  
It provides:

- Accurate predictions using **Linear Regression**  
- Visualization of **actual vs predicted sales**  
- **Monthly trend analysis**  
- **Business insights** such as peak months and weekend vs weekday sales


Tools & Libraries Used:

- Python 3.13  
- Pandas, NumPy  
- Matplotlib, Seaborn  
- Scikit-learn (Linear Regression)  
- Streamlit for interactive dashboard  



Folder Structure


Project5-SalesForecast/
├─ sales_data.csv # Historical sales dataset
├─ sales_forecast_app.py # Streamlit app
├─ README.md # Project documentation (this file)
├─ 01_terminal_run.png # Screenshot of terminal
├─ 02_sample_data.png # Screenshot of sample data
├─ 03_actual_vs_predicted.png # Screenshot of plot
├─ 04_monthly_sales.png # Screenshot of monthly trends
├─ 05_business_insights.png # Screenshot of insights




How to Run the Project

1. **Clone the repository** (or place the folder on your computer)  

```bash
git clone <your-repo-link>
cd Project5-SalesForecast

2. Install required libraries

pip3 install streamlit pandas numpy matplotlib seaborn scikit-learn

3. Run the Streamlit app

streamlit run sales_forecast_app.py

This will open a web browser with the interactive dashboard.


Project Output

The dashboard displays:
Sample of historical sales data
Actual vs Predicted Sales plot
Average Monthly Sales bar chart
Business insights:
Highest and lowest sales months
Average weekday vs weekend sales
(Screenshots are included in this folder)


Business Relevance

This project demonstrates time-based machine learning forecasting, which is useful for:

Inventory planning
Revenue prediction
Decision making for business analysts and data scientists