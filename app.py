import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(
    page_title="Smart Retail Analytics",
    page_icon="🛍️",
    layout="wide"
)

st.title("🛍️ Smart Retail Business Analytics")
st.caption("Sales, Profit and Inventory Management Dashboard")

data = {
    "Date": [
        "2026-01-05", "2026-01-10", "2026-01-15",
        "2026-02-03", "2026-02-12", "2026-02-18",
        "2026-03-04", "2026-03-11", "2026-03-20",
        "2026-04-02", "2026-04-14", "2026-04-22"
    ],
    "Product": [
        "T-Shirt", "Jeans", "Saree", "Shirt",
        "Kurti", "T-Shirt", "Jeans", "Saree",
        "Shirt", "Kurti", "T-Shirt", "Jeans"
    ],
    "Category": [
        "Clothing", "Clothing", "Traditional", "Clothing",
        "Traditional", "Clothing", "Clothing", "Traditional",
        "Clothing", "Traditional", "Clothing", "Clothing"
    ],
    "Quantity": [10, 5, 4, 8, 12, 15, 7, 6, 9, 10, 20, 8],
    "Price": [499, 999, 1499, 799, 699, 499, 999, 1499, 799, 699, 499, 999],
    "Cost": [250, 550, 800, 400, 350, 250, 550, 800, 400, 350, 250, 550],
    "Stock": [50, 8, 15, 6, 30, 40, 5, 12, 25, 4, 35, 18]
}

df = pd.DataFrame(data)
df["Date"] = pd.to_datetime(df["Date"])
df["Revenue"] = df["Quantity"] * df["Price"]
df["Profit"] = df["Quantity"] * (df["Price"] - df["Cost"])

st.sidebar.header("Dashboard Filters")

categories = ["All"] + sorted(df["Category"].unique().tolist())
selected_category = st.sidebar.selectbox("Select Category", categories)

if selected_category != "All":
    filtered = df[df["Category"] == selected_category]
else:
    filtered = df.copy()

total_revenue = filtered["Revenue"].sum()
total_profit = filtered["Profit"].sum()
total_orders = filtered["Quantity"].sum()
best_product = (
    filtered.groupby("Product")["Quantity"].sum().idxmax()
    if not filtered.empty else "N/A"
)

st.subheader("Business Overview")

c1, c2, c3, c4 = st.columns(4)

c1.metric("Total Revenue", f"₹{total_revenue:,.0f}")
c2.metric("Total Profit", f"₹{total_profit:,.0f}")
c3.metric("Units Sold", f"{total_orders:,}")
c4.metric("Best Seller", best_product)

st.divider()

left, right = st.columns(2)

with left:
    st.subheader("Monthly Sales Analysis")
    monthly = filtered.groupby(
        filtered["Date"].dt.strftime("%b")
    )["Revenue"].sum().reset_index()
    monthly.columns = ["Month", "Revenue"]

    fig = px.bar(
        monthly, x="Month", y="Revenue",
        title="Monthly Revenue",
        color="Revenue"
    )
    st.plotly_chart(fig, use_container_width=True)

with right:
    st.subheader("Product Performance")
    product_sales = filtered.groupby("Product")[
        "Quantity"
    ].sum().reset_index()

    fig2 = px.pie(
        product_sales,
        names="Product",
        values="Quantity",
        title="Units Sold by Product",
        hole=0.4
    )
    st.plotly_chart(fig2, use_container_width=True)

st.divider()

st.subheader("Profit Analysis")

profit_data = filtered.groupby("Product")[
    "Profit"
].sum().reset_index()

fig3 = px.bar(
    profit_data,
    x="Product",
    y="Profit",
    color="Profit",
    title="Profit by Product"
)
st.plotly_chart(fig3, use_container_width=True)

st.divider()

st.subheader("📦 Inventory Management")

inventory = df.groupby("Product")["Stock"].min().reset_index()
inventory.columns = ["Product", "Available Stock"]

st.dataframe(inventory, use_container_width=True)

low_stock = inventory[inventory["Available Stock"] <= 8]

if not low_stock.empty:
    st.warning(
        "Low stock alert: " +
        ", ".join(low_stock["Product"].tolist())
    )
else:
    st.success("All products have sufficient stock.")

st.divider()

st.subheader("💡 Business Recommendations")

if not filtered.empty:
    st.write(
        f"1. Focus on promoting {best_product}, "
        "which has the highest sales volume."
    )

    if total_profit > 0:
        st.write(
            "2. Your selected products are generating profit. "
            "Continue monitoring their performance."
        )

    if not low_stock.empty:
        st.write(
            "3. Restock these products soon: " +
            ", ".join(low_stock["Product"].tolist())
        )

st.divider()

st.subheader("📋 Detailed Sales Report")

st.dataframe(filtered, use_container_width=True)

csv = filtered.to_csv(index=False).encode("utf-8")

st.download_button(
    "Download Sales Report",
    data=csv,
    file_name="retail_sales_report.csv",
    mime="text/csv"
)

st.caption(
    "Smart Retail Business Analytics | "
    "Developed using Python, Pandas, Streamlit and Plotly"
)