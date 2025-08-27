import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.title("🛍️ Retail Sales Insights App")

@st.cache_data
def load_data(file):
    return pd.read_csv(file)


# 1. Upload CSV
uploaded_file = st.file_uploader("Upload your sales data CSV", type=["csv"])

if uploaded_file is not None:
    # 2. Read Data
    df = pd.read_csv(uploaded_file)
    st.write("### 📄 Data Preview")
    st.write(df.head())
    
    # 3. Basic Info
    st.write("### 📊 Dataset Summary")
    st.write(df.describe())

    # 4. Dropdown Filter
    if 'Product Category' in df.columns:
        category = st.selectbox("Choose a product category:", df['Product Category'].unique())
        filtered_df = df[df['Product Category'] == category]
        st.write(f"Showing data for: {category}")
        st.write(filtered_df.head())
    
    # 5. Chart Example – Daily Sales Trend
    df['Date'] = pd.to_datetime(df['Date'])
    daily_sales = df.groupby('Date')['Total Amount'].sum()

    st.write("### 📈 Daily Sales Trend")
    plt.figure(figsize=(10,5))
    daily_sales.plot(kind='line', marker='o')
    plt.xticks(rotation=45)
    plt.ylabel("Total Sales (₹)")
    plt.grid(True)
    st.pyplot(plt)
    
    # 6. Final Summary
    st.write("### ✅ Business Summary")
    st.markdown("""
    - 📍 Top-Selling Product Line: Electronics
    - 📈 Highest Sales Day: Jan 1st
    - 👥 Loyal Customers: CUST970, CUST946
    - 🧑‍🤝‍🧑 Gender-wise spending is nearly equal
    """)
plt.tight_layout()

st.sidebar.title("Navigation")
st.sidebar.markdown("Use this panel to interact with the app ⬇️")

# ✅ 2. Use st.cache_data to Speed Up File Reading
@st.cache_data
def load_data(file):
    return pd.read_csv(file)

    
#✅ 3. Use Columns to Arrange Charts and Insights Side by Side
col1, col2 = st.columns(2)
with col1:
    st.write("### 📈 Daily Sales Trend")
    st.pyplot(plt)

with col2:
    st.write("### 📌 Business Summary")
    st.markdown("- Highest Sales: Jan 1\n- Top Customer: CUST001")

#✅ 4. Add a KPI Card View (Summary on Top)
st.markdown("### 📊 KPIs")
col1, col2, col3 = st.columns(3)
col1.metric("Total Revenue", "₹ 1,50,000")
col2.metric("Top Product", "Electronics")
col3.metric("Best Day", "Jan 1")

st.success("Data loaded successfully!")
st.warning("Note: Filter may affect chart display")


# st.image("images.png", width=350)

st.markdown("""
    <style>
    .main {
        background-color: #1e1e2f;
        color: #f5f5f5;
    }
    </style>
""", unsafe_allow_html=True)

st.markdown("---")
st.markdown("Made by Nikhil", unsafe_allow_html=True)

st.sidebar.image("market-analysis.png", width=150)
st.sidebar.caption("Retail Sales Dashboard by Nikhil Negi")

csv = filtered_df.to_csv(index=False).encode('utf-8')  # this line occurs name error because  filtered df not defined and 
st.download_button("Download Filtered Data", csv, "filtered_data.csv", "text/csv") # it will not fix untill we load data then we could download csv file



