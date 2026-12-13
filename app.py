"""
Interactive Streamlit dashboard.
Run from this folder: streamlit run app.py
"""
from pathlib import Path
import pandas as pd
import plotly.express as px
import streamlit as st

ROOT = Path(__file__).resolve().parent
DATA = ROOT / "dataset" / "superstore_demo.csv"

st.set_page_config(page_title="Superstore Sales Dashboard", page_icon="📊", layout="wide")
st.markdown("""
<style>
.main {background-color:#f5f7fb;}
[data-testid="stMetric"] {background:#ffffff;padding:16px;border-radius:12px;border:1px solid #e6eaf2;}
.block-container {padding-top:1.6rem;}
</style>
""", unsafe_allow_html=True)

@st.cache_data
def load_data():
    d = pd.read_csv(DATA, parse_dates=["Order Date"])
    d["Year-Month"] = d["Order Date"].dt.to_period("M").astype(str)
    return d

df = load_data()
st.title("📊 Superstore Sales & Profit Dashboard")
st.caption("Interactive data visualization | Included dataset is synthetic demo data for learning.")

with st.sidebar:
    st.header("Dashboard Filters")
    regions = st.multiselect("Region", sorted(df["Region"].unique()), default=sorted(df["Region"].unique()))
    categories = st.multiselect("Category", sorted(df["Category"].unique()), default=sorted(df["Category"].unique()))
    min_date, max_date = df["Order Date"].min().date(), df["Order Date"].max().date()
    date_range = st.date_input("Order date range", value=(min_date, max_date), min_value=min_date, max_value=max_date)
    if len(date_range) == 2:
        start_date, end_date = date_range
    else:
        start_date, end_date = min_date, max_date

filtered = df[
    df["Region"].isin(regions) &
    df["Category"].isin(categories) &
    df["Order Date"].dt.date.between(start_date, end_date)
]
if filtered.empty:
    st.warning("No records match these filters. Please widen your selection.")
    st.stop()

sales = filtered["Sales"].sum()
profit = filtered["Profit"].sum()
orders = filtered["Order ID"].nunique()
qty = filtered["Quantity"].sum()
m1,m2,m3,m4 = st.columns(4)
m1.metric("Total Sales", f"${sales:,.0f}")
m2.metric("Total Profit", f"${profit:,.0f}")
m3.metric("Total Orders", f"{orders:,}")
m4.metric("Units Sold", f"{qty:,}")

st.divider()
left, right = st.columns(2)
with left:
    bar = filtered.groupby("Category", as_index=False)["Sales"].sum().sort_values("Sales", ascending=False)
    st.plotly_chart(px.bar(bar, x="Category", y="Sales", color="Category", title="Sales by Category", text_auto=".2s"), use_container_width=True)
with right:
    monthly = filtered.set_index("Order Date").resample("MS")["Sales"].sum().reset_index()
    st.plotly_chart(px.line(monthly, x="Order Date", y="Sales", markers=True, title="Monthly Sales Trend"), use_container_width=True)

left, right = st.columns(2)
with left:
    region = filtered.groupby("Region", as_index=False)["Sales"].sum()
    st.plotly_chart(px.pie(region, names="Region", values="Sales", hole=.42, title="Sales Share by Region"), use_container_width=True)
with right:
    st.plotly_chart(px.histogram(filtered, x="Sales", nbins=30, marginal="box", title="Order-Line Sales Distribution"), use_container_width=True)

st.plotly_chart(px.scatter(filtered, x="Sales", y="Profit", color="Category", size="Quantity",
                           hover_data=["Region","Sub-Category","Order Date"],
                           title="Sales vs Profit"), use_container_width=True)

st.subheader("Key Business Insights")
c1,c2,c3 = st.columns(3)
c1.info(f"Top sales category: **{filtered.groupby('Category')['Sales'].sum().idxmax()}**")
c2.info(f"Top profit region: **{filtered.groupby('Region')['Profit'].sum().idxmax()}**")
peak = filtered.set_index("Order Date").resample("MS")["Sales"].sum()
c3.info(f"Peak sales month: **{peak.idxmax():%B %Y}**")

with st.expander("View filtered data"):
    st.dataframe(filtered, use_container_width=True, hide_index=True)
    st.download_button("Download filtered CSV", filtered.to_csv(index=False).encode("utf-8"),
                       file_name="filtered_superstore_data.csv", mime="text/csv")
