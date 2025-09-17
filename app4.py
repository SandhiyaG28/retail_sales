import streamlit as st
import pandas as pd
import plotly.express as px

# Load dataset
df = pd.read_csv("C:/Users/SandhiyaG/Downloads/retail_sales_dataset.csv")
df['Date'] = pd.to_datetime(df['Date'])

st.title("Retail Sales Dashboard")

# Data Preview
st.subheader("📋 Data Preview")
st.dataframe(df.head())

# Summary Statistics
st.subheader("📊 Summary Statistics")
st.write(df[['Total Amount', 'Price per Unit', 'Quantity']].describe())

# Sales Over Time
st.subheader("📈 Sales Over Time")
sales_over_time = df.groupby('Date')['Total Amount'].sum().reset_index()
fig1 = px.line(sales_over_time, x='Date', y='Total Amount', title='Sales Over Time')
st.plotly_chart(fig1)

# Top-Selling Product Categories
st.subheader("🏆 Top-Selling Product Categories")
top_products = df.groupby('Product Category')['Total Amount'].sum().reset_index().sort_values(by='Total Amount', ascending=False)
fig2 = px.bar(top_products, x='Product Category', y='Total Amount', title='Top-Selling Product Categories')
st.plotly_chart(fig2)

# Category-Wise Sales Distribution
st.subheader("🥧 Category-Wise Sales Distribution")
fig3 = px.pie(top_products, names='Product Category', values='Total Amount', title='Sales Distribution by Category')
st.plotly_chart(fig3)
