import streamlit as st
import pandas as pd
from pathlib import Path

st.set_page_config(
    page_title="Factory Optimization Dashboard",
    page_icon="🏭",
    layout="wide"
)

st.title("🏭 Factory Optimization Dashboard")
st.write("Shipping Performance, Profitability and Factory Optimization Analysis")

# Load dataset
file_path = Path(__file__).with_name("Factory_Dashboard_Data.csv")
df = pd.read_csv(file_path)

# Convert numeric columns
numeric_cols = ["Sales", "Gross Profit", "Cost", "Units", "Shipping Lead Time"]
for col in numeric_cols:
    if col in df.columns:
        df[col] = pd.to_numeric(df[col], errors="coerce")

st.sidebar.header("Dashboard Filters")

filtered_df = df.copy()

# Region filter
if "Region" in df.columns:
    regions = st.sidebar.multiselect(
        "Select Region",
        sorted(df["Region"].dropna().unique()),
        default=sorted(df["Region"].dropna().unique())
    )
    filtered_df = filtered_df[filtered_df["Region"].isin(regions)]

# Product filter
if "Product Name" in df.columns:
    products = st.sidebar.multiselect(
        "Select Product",
        sorted(df["Product Name"].dropna().unique())
    )
    if products:
        filtered_df = filtered_df[filtered_df["Product Name"].isin(products)]

# Shipping mode filter
if "Ship Mode" in df.columns:
    modes = st.sidebar.multiselect(
        "Select Shipping Mode",
        sorted(df["Ship Mode"].dropna().unique())
    )
    if modes:
        filtered_df = filtered_df[filtered_df["Ship Mode"].isin(modes)]

# Division filter
if "Division" in df.columns:
    divisions = st.sidebar.multiselect(
        "Select Division",
        sorted(df["Division"].dropna().unique())
    )
    if divisions:
        filtered_df = filtered_df[filtered_df["Division"].isin(divisions)]

st.subheader("Key Performance Indicators")

c1, c2, c3, c4 = st.columns(4)

c1.metric("Total Orders", f"{len(filtered_df):,}")

if "Shipping Lead Time" in filtered_df.columns:
    c2.metric(
        "Average Shipping Lead Time",
        f"{filtered_df['Shipping Lead Time'].mean():,.2f}"
    )

if "Sales" in filtered_df.columns:
    c3.metric("Total Sales", f"{filtered_df['Sales'].sum():,.2f}")

if "Gross Profit" in filtered_df.columns:
    c4.metric("Total Gross Profit", f"{filtered_df['Gross Profit'].sum():,.2f}")

st.divider()

st.subheader("Shipping Performance Analysis")

if "Region" in filtered_df.columns and "Shipping Lead Time" in filtered_df.columns:
    region_data = filtered_df.groupby("Region")["Shipping Lead Time"].mean().sort_values()
    st.write("Average Shipping Lead Time by Region")
    st.bar_chart(region_data)

if "Product Name" in filtered_df.columns and "Shipping Lead Time" in filtered_df.columns:
    product_data = (
        filtered_df.groupby("Product Name")["Shipping Lead Time"]
        .mean()
        .sort_values(ascending=False)
        .head(10)
    )
    st.write("Top 10 Products with Longest Average Shipping Lead Time")
    st.bar_chart(product_data)

st.divider()

st.subheader("Profitability Analysis")

if "Product Name" in filtered_df.columns and "Gross Profit" in filtered_df.columns:
    profit_data = (
        filtered_df.groupby("Product Name")["Gross Profit"]
        .sum()
        .sort_values(ascending=False)
        .head(10)
    )
    st.write("Top 10 Products by Gross Profit")
    st.bar_chart(profit_data)

if "Ship Mode" in filtered_df.columns and "Gross Profit" in filtered_df.columns:
    shipping_profit = filtered_df.groupby("Ship Mode")["Gross Profit"].sum()
    st.write("Gross Profit by Shipping Mode")
    st.bar_chart(shipping_profit)

st.divider()

st.subheader("Shipping Time vs Profit")

if "Shipping Lead Time" in filtered_df.columns and "Gross Profit" in filtered_df.columns:
    chart_data = filtered_df[["Shipping Lead Time", "Gross Profit"]].dropna()
    st.scatter_chart(
        chart_data,
        x="Shipping Lead Time",
        y="Gross Profit"
    )

st.divider()

st.subheader("Filtered Dataset")
st.write(f"Showing {len(filtered_df):,} records")
st.dataframe(filtered_df, use_container_width=True)

st.success("Factory Optimization Dashboard loaded successfully!")
