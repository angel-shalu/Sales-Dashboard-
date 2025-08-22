import pandas as pd
import matplotlib.pyplot as plt
import streamlit as st
import plotly.express as px

# Load data (skip comment line if present)
data = pd.read_csv("sales_data.csv", comment="#")


# 🔹 Auto-detect important columns
col_map = {}
for col in data.columns:
    cname = col.lower()
    if "date" in cname:
        col_map["date"] = col
    elif "product" in cname or "item" in cname:
        col_map["product"] = col
    elif "region" in cname or "area" in cname:
        col_map["region"] = col
    elif "sale" in cname or "revenue" in cname or "amount" in cname:
        col_map["sales"] = col
    elif "qty" in cname or "quantity" in cname or "units" in cname:
        col_map["quantity"] = col

# Custom CSS for modern look
st.markdown(
    """
    <style>
    .landing-bg {
        background: linear-gradient(135deg, #f8fafc 0%, #e0e7ff 100%);
        min-height: 100vh;
        display: flex;
        flex-direction: column;
        align-items: center;
        justify-content: center;
    }
    .landing-card {
        background: #fff;
        border-radius: 1.5rem;
        box-shadow: 0 4px 24px rgba(0,0,0,0.08);
        padding: 2.5rem 2rem;
        max-width: 480px;
        text-align: center;
        margin-top: 2rem;
    }
    .landing-title {
        font-size: 2.5rem;
        font-weight: 700;
        color: #4f46e5;
        margin-bottom: 1rem;
    }
    .landing-desc {
        font-size: 1.2rem;
        color: #374151;
        margin-bottom: 2rem;
    }
    .get-started-btn button {
        background: linear-gradient(90deg, #6366f1 0%, #818cf8 100%);
        color: #fff;
        font-size: 1.1rem;
        font-weight: 600;
        border-radius: 2rem;
        padding: 0.75rem 2.5rem;
        border: none;
        box-shadow: 0 2px 8px rgba(99,102,241,0.12);
        transition: background 0.2s;
    }
    .get-started-btn button:hover {
        background: linear-gradient(90deg, #818cf8 0%, #6366f1 100%);
    }
    .stDataFrame, .stTable {
        background: #f8fafc;
        border-radius: 1rem;
        box-shadow: 0 2px 8px rgba(99,102,241,0.06);
    }
    .stPlotlyChart, .stImage, .stAltairChart, .stVegaLiteChart {
        background: #fff;
        border-radius: 1rem;
        box-shadow: 0 2px 8px rgba(99,102,241,0.08);
        padding: 1rem;
    }
    </style>
    """,
    unsafe_allow_html=True
)

# Landing page state
if "show_dashboard" not in st.session_state:
    st.session_state.show_dashboard = False



# Landing Page (Streamlit + custom HTML/CSS, interactive)
if not st.session_state.show_dashboard:
        st.markdown(
                '''
                <style>
                html, body {
                    font-family: 'Montserrat', sans-serif !important;
                    margin: 0;
                    padding: 0;
                    height: 100%;
                    background: linear-gradient(135deg, #000000 0%, #111827 50%, #1f2937 100%);
                    display: flex;
                    justify-content: center;
                    align-items: center;
                    color: white;
                    overflow: hidden;
                }
                .animated-bg {
                    background: linear-gradient(270deg, #0f172a, #1e293b, #111111, #0f172a);
                    background-size: 800% 800%;
                    animation: gradientMove 18s ease infinite;
                    position: fixed;
                    top: 0; left: 0;
                    height: 100%;
                    width: 100%;
                    z-index: -1;
                }
                @keyframes gradientMove {
                    0% {background-position:0% 50%}
                    50% {background-position:100% 50%}
                    100% {background-position:0% 50%}
                }
                .glass-card {
                    background: rgba(255, 255, 255, 0.05);
                    border-radius: 1.5rem;
                    box-shadow: 0 8px 32px 0 rgba(0,0,0,0.8);
                    backdrop-filter: blur(10px);
                    -webkit-backdrop-filter: blur(10px);
                    border: 1px solid rgba(255,255,255,0.15);
                    padding: 2.5rem 2rem;
                    max-width: 520px;
                    text-align: center;
                    transition: transform 0.3s ease, box-shadow 0.3s ease;
                }
                .glass-card:hover {
                    transform: scale(1.03);
                    box-shadow: 0 12px 40px 0 rgba(99,102,241,0.3);
                }
                .landing-title {
                    font-size: 2.7rem;
                    font-weight: 800;
                    background: linear-gradient(90deg, #60a5fa, #a78bfa, #f472b6);
                    -webkit-background-clip: text;
                    -webkit-text-fill-color: transparent;
                    margin-bottom: 1rem;
                    text-shadow: 0 0 18px rgba(167, 139, 250, 0.5);
                }
                .landing-desc {
                    font-size: 1.25rem;
                    color: #d1d5db;
                    margin-bottom: 2rem;
                    font-weight: 400;
                }
                .get-started-btn button {
                    background: linear-gradient(90deg, #3b82f6 0%, #a855f7 100%);
                    color: #fff;
                    font-size: 1.2rem;
                    font-weight: 700;
                    border-radius: 2rem;
                    padding: 0.85rem 2.8rem;
                    border: none;
                    box-shadow: 0 0 15px rgba(168,85,247,0.5), 0 0 30px rgba(59,130,246,0.3);
                    transition: background 0.2s, transform 0.2s, box-shadow 0.2s;
                    cursor: pointer;
                }
                .get-started-btn button:hover {
                    background: linear-gradient(90deg, #a855f7 0%, #3b82f6 100%);
                    transform: scale(1.08);
                    box-shadow: 0 0 20px rgba(59,130,246,0.7), 0 0 40px rgba(168,85,247,0.6);
                }
                .icon-animate {
                    animation: bounce 1.5s infinite alternate;
                }
                @keyframes bounce {
                    0% { transform: translateY(0); }
                    100% { transform: translateY(-12px); }
                }
                </style>
                <div class="animated-bg"></div>
                <div class="glass-card">
                    <h1 class="landing-title">Welcome to Sales Dashboard</h1>
                    <p class="landing-desc">Interactive insights powered by Pandas, Matplotlib & Streamlit.</p>
                    <div class="get-started-btn">
                        <!-- Streamlit button will be rendered below -->
                    </div>
                </div>
                ''', unsafe_allow_html=True)
        # Place the Streamlit button below the HTML so it appears in the right spot
        if st.button("🚀 Get Started", key="get_started_btn", help="Enter the dashboard", use_container_width=True):
                st.session_state.show_dashboard = True
                st.rerun()
        st.stop()

# Check if required columns exist
required = ["date", "product", "region", "sales", "quantity"]
missing = [c for c in required if c not in col_map]
if missing:
    st.error(f"Missing required columns in CSV: {missing}")
    st.write("Detected columns:", data.columns.tolist())
    st.stop()

# Parse dates safely
data[col_map["date"]] = pd.to_datetime(data[col_map["date"]], errors="coerce")

# ---------------------------
# Dashboard
# ---------------------------

# --- Dashboard ---
st.title("📊 Sales Dashboard")
st.markdown(
    """
    <div style='font-size:1.15rem; color:#6366f1; margin-bottom:1.5rem;'>
    Welcome to your interactive sales analytics platform!<br>
    <b>Use the filters on the left to explore your data, discover trends, and make data-driven decisions.</b>
    </div>
    """,
    unsafe_allow_html=True
)

# Sidebar filters
st.sidebar.header("Filter Data")
products = st.sidebar.multiselect(
    "Select Product(s)",
    options=data[col_map["product"]].unique(),
    default=list(data[col_map["product"]].unique())
)
regions = st.sidebar.multiselect(
    "Select Region(s)",
    options=data[col_map["region"]].unique(),
    default=list(data[col_map["region"]].unique())
)
min_date = data[col_map["date"]].min().date()
max_date = data[col_map["date"]].max().date()
date_range = st.sidebar.date_input(
    "Select Date Range",
    [min_date, max_date],
    min_value=min_date,
    max_value=max_date
)


# Filter data
df = data[(data[col_map["product"]].isin(products)) & (data[col_map["region"]].isin(regions))]
try:
    # Handle both single date and range selection
    if isinstance(date_range, tuple) or isinstance(date_range, list):
        start_date = pd.to_datetime(date_range[0])
        end_date = pd.to_datetime(date_range[1])
    else:
        start_date = end_date = pd.to_datetime(date_range)
    df = df[(df[col_map["date"]] >= start_date) & (df[col_map["date"]] <= end_date)]
except Exception as e:
    st.warning(f"Date filter error: {e}")

if df.empty:
    st.warning("No data available for the selected filters.")
    st.stop()


st.subheader("🗂️ Filtered Sales Data")
st.markdown(
    """
    <span style='color:#64748b;'>Below is your filtered sales data. Use the filters to update the table and all charts instantly.</span>
    """,
    unsafe_allow_html=True
)
st.dataframe(df, use_container_width=True, hide_index=True)


# Advanced Custom CSS for modern, glassmorphism, animated, and beautiful dashboard
st.markdown(
    """
    <link href='https://fonts.googleapis.com/css?family=Montserrat:700,400&display=swap' rel='stylesheet'>
    <style>
    html, body, [class*="css"] {
        font-family: 'Montserrat', sans-serif !important;
    }
    body {
        background: linear-gradient(120deg, #f8fafc 0%, #e0e7ff 50%, #c7d2fe 100%);
        min-height: 100vh;
    }
    .animated-bg {
        background: linear-gradient(270deg, #6366f1, #818cf8, #f472b6, #facc15, #34d399, #38bdf8, #6366f1);
        background-size: 1400% 1400%;
        animation: gradientMove 18s ease infinite;
        min-height: 100vh;
        width: 100vw;
        position: fixed;
        top: 0; left: 0; z-index: -1;
    }
    @keyframes gradientMove {
        0% {background-position:0% 50%}
        50% {background-position:100% 50%}
        100% {background-position:0% 50%}
    }
    .glass-card {
        background: rgba(255,255,255,0.25);
        border-radius: 1.5rem;
        box-shadow: 0 8px 32px 0 rgba(31,38,135,0.18);
        backdrop-filter: blur(8px);
        -webkit-backdrop-filter: blur(8px);
        border: 1px solid rgba(255,255,255,0.18);
        padding: 2.5rem 2rem;
        max-width: 520px;
        text-align: center;
        margin-top: 2rem;
        margin-bottom: 2rem;
        transition: box-shadow 0.3s;
    }
    .glass-card:hover {
        box-shadow: 0 12px 40px 0 rgba(99,102,241,0.18);
    }
    .landing-title {
        font-size: 2.7rem;
        font-weight: 800;
        color: #4f46e5;
        margin-bottom: 1rem;
        letter-spacing: 1px;
        text-shadow: 0 2px 8px #e0e7ff;
    }
    .landing-desc {
        font-size: 1.25rem;
        color: #374151;
        margin-bottom: 2rem;
        font-weight: 500;
    }
    .get-started-btn button {
        background: linear-gradient(90deg, #6366f1 0%, #818cf8 100%);
        color: #fff;
        font-size: 1.1rem;
        font-weight: 700;
        border-radius: 2rem;
        padding: 0.75rem 2.5rem;
        border: none;
        box-shadow: 0 2px 8px rgba(99,102,241,0.12);
        transition: background 0.2s, transform 0.2s;
    }
    .get-started-btn button:hover {
        background: linear-gradient(90deg, #818cf8 0%, #6366f1 100%);
        transform: scale(1.05);
    }
    .icon-animate {
        animation: bounce 1.5s infinite alternate;
    }
    @keyframes bounce {
        0% { transform: translateY(0); }
        100% { transform: translateY(-12px); }
    }
    .stDataFrame, .stTable {
        background: #f8fafc;
        border-radius: 1rem;
        box-shadow: 0 2px 8px rgba(99,102,241,0.06);
    }
    .stPlotlyChart, .stImage, .stAltairChart, .stVegaLiteChart {
        background: #fff;
        border-radius: 1rem;
        box-shadow: 0 2px 8px rgba(99,102,241,0.08);
        padding: 1rem;
    }
    </style>

    <div class='animated-bg'></div>
""", unsafe_allow_html=True)



# --- Quantity Sold by Product ---
st.markdown("<b>Bar Chart: Quantity Sold by Product</b>", unsafe_allow_html=True)
st.markdown(
    """
    <span style='color:#64748b;'>Track the number of units sold for each product. Identify volume leaders and laggards.</span>
    """,
    unsafe_allow_html=True
)
product_qty = df.groupby(col_map["product"])[col_map["quantity"]].sum().reset_index()
fig4 = px.bar(
    product_qty,
    x=col_map["product"],
    y=col_map["quantity"],
    color=col_map["quantity"],
    color_continuous_scale="Purples",
    title="Total Quantity Sold by Product",
    text_auto=True
)
fig4.update_layout(
    xaxis_title="Product",
    yaxis_title="Total Quantity",
    plot_bgcolor="#f8fafc",
    height=400
)
st.plotly_chart(fig4, use_container_width=True)


# --- More Graphs Section ---
st.markdown("---")
st.subheader("📊 More Visualizations")

# --- Scatter Plot: Sales vs Quantity by Product ---
st.markdown("<b>Scatter Plot: Sales vs Quantity by Product</b>", unsafe_allow_html=True)
# Each point is a product, showing its total sales and quantity
scatter_df = df.groupby(col_map["product"])[[col_map["sales"], col_map["quantity"]]].sum().reset_index()
fig_scatter = px.scatter(
    scatter_df,
    x=col_map["quantity"],
    y=col_map["sales"],
    text=col_map["product"],
    color=col_map["sales"],
    
    color_continuous_scale="Viridis",
    labels={col_map["quantity"]: "Total Quantity", col_map["sales"]: "Total Sales"},
    title="Sales vs Quantity by Product"
)
fig_scatter.update_traces(textposition='top center')
fig_scatter.update_layout(height=400)
st.plotly_chart(fig_scatter, use_container_width=True)

# --- Box Plot: Sales Distribution by Region ---
st.markdown("<b>Box Plot: Sales Distribution by Region</b>", unsafe_allow_html=True)
# Shows spread and outliers of sales in each region
fig_box = px.box(
    df,
    x=col_map["region"],
    y=col_map["sales"],
    color=col_map["region"],
    title="Sales Distribution by Region",
    points="all"
)
fig_box.update_layout(height=400)
st.plotly_chart(fig_box, use_container_width=True)

# --- Area Chart: Cumulative Sales Over Time ---
st.markdown("<b>Area Chart: Cumulative Sales Over Time</b>", unsafe_allow_html=True)
# Shows how sales accumulate over time
area_df = df[[col_map["date"], col_map["sales"]]].sort_values(col_map["date"])
area_df["Cumulative Sales"] = area_df[col_map["sales"]].cumsum()
fig_area = px.area(
    area_df,
    x=col_map["date"],
    y="Cumulative Sales",
    title="Cumulative Sales Over Time",
    color_discrete_sequence=["#6366f1"]
)
fig_area.update_layout(height=400)
st.plotly_chart(fig_area, use_container_width=True)


st.markdown("---")
st.markdown(
    """
    <div style='text-align:center; color:#6366f1; font-size:1.1rem;'>
    <b>Built with Pandas, Matplotlib, and Streamlit</b><br>
    <span style='color:#64748b;'>Crafted for clarity, speed, and business growth.</span>
    </div>
    """,
    unsafe_allow_html=True
)
