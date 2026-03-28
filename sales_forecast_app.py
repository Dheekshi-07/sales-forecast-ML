# app.py
import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_squared_error, mean_absolute_error, r2_score

st.title("📊 Sales Forecasting Dashboard")

# -----------------------------
# 1️⃣ Load data
# -----------------------------
df = pd.read_csv("sales_data.csv", parse_dates=["Date"])
st.subheader("Sample Data")
st.dataframe(df.head(10))

# -----------------------------
# 2️⃣ Feature Engineering
# -----------------------------
df['Day'] = df['Date'].dt.day
df['Month'] = df['Date'].dt.month
df['Weekday'] = df['Date'].dt.weekday
df['Is_Weekend'] = df['Weekday'].apply(lambda x: 1 if x >= 5 else 0)

X = df[['Day', 'Month', 'Weekday', 'Is_Weekend']]
y = df['Sales']

# Train a simple Linear Regression
model = LinearRegression()
model.fit(X, y)
df['Predicted_Sales'] = model.predict(X)

# -----------------------------
# 3️⃣ Metrics
# -----------------------------
mse = mean_squared_error(y, df['Predicted_Sales'])
mae = mean_absolute_error(y, df['Predicted_Sales'])
r2 = r2_score(y, df['Predicted_Sales'])

st.subheader("Model Evaluation")
st.write(f"Mean Squared Error (MSE): {mse:.2f}")
st.write(f"Mean Absolute Error (MAE): {mae:.2f}")
st.write(f"R² Score: {r2:.2f}")

# -----------------------------
# 4️⃣ Plots
# -----------------------------
st.subheader("Actual vs Predicted Sales")
fig, ax = plt.subplots(figsize=(12,5))
ax.plot(df['Date'], df['Sales'], label="Actual Sales", color='blue')
ax.plot(df['Date'], df['Predicted_Sales'], label="Predicted Sales", color='red')
ax.set_xlabel("Date")
ax.set_ylabel("Sales")
ax.legend()
st.pyplot(fig)

# Monthly sales
st.subheader("Average Monthly Sales")
monthly_sales = df.groupby('Month')['Sales'].mean()
fig2, ax2 = plt.subplots()
sns.barplot(x=monthly_sales.index, y=monthly_sales.values, palette='Blues_d', ax=ax2)
ax2.set_xlabel("Month")
ax2.set_ylabel("Average Sales")
st.pyplot(fig2)

# -----------------------------
# 5️⃣ Business Insights
# -----------------------------
st.subheader("Business Insights")
st.write(f"Highest average sales month: {monthly_sales.idxmax()} ({monthly_sales.max():.0f} sales)")
st.write(f"Lowest average sales month: {monthly_sales.idxmin()} ({monthly_sales.min():.0f} sales)")
weekend_sales = df.groupby('Is_Weekend')['Sales'].mean()
st.write(f"Average weekday sales: {weekend_sales[0]:.0f}")
st.write(f"Average weekend sales: {weekend_sales[1]:.0f}")