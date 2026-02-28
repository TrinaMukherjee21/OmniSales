import streamlit as st
from analytics import preprocess_data, segment_customers, get_bundles
from model_evaluation import get_performance_metrics

# --- Professional Configuration ---
st.set_page_config(page_title="OmniSales Insights", page_icon="📈", layout="wide")

# Sidebar for Professional Navigation
st.sidebar.title("OmniSales AI 🛰️")
page = st.sidebar.radio("Navigate System", ["🏠 Home", "👥 Customer Lab", "🔮 AI Predictor", "📊 System Health"])

# Load Data
raw_data, profiles = preprocess_data('retail_data.csv')
profiles = segment_customers(profiles)

if page == "🏠 Home":
    st.title("OmniSales Business Intelligence")
    
    # Metric Cards in Containers for Professional UI
    c1, c2, c3, c4 = st.columns(4)
    c1.metric("Total Revenue", f"${raw_data['Price'].sum():,.2f}")
    c2.metric("Active Shoppers", len(profiles))
    c3.metric("Avg Rating", f"⭐ {raw_data['Rating'].mean():.1f}")
    c4.metric("Transactions", len(raw_data))

    st.subheader("Sales Activity Trend")
    st.line_chart(raw_data.groupby('TransactionDate')['Price'].sum())

elif page == "👥 Customer Lab":
    st.title("Customer Segmentation & Insights")
    tab1, tab2 = st.tabs(["Market Split", "Targeted List"])
    
    with tab1:
        st.bar_chart(profiles['Segment'].value_counts())
    with tab2:
        st.write("Customers for Personalized Marketing:")
        st.dataframe(profiles[profiles['Segment'] == '💎 High-Value'], use_container_width=True)

elif page == "🔮 AI Predictor":
    st.title("Predictive Analysis")
    # Pop-up notification for user friendliness
    st.toast("AI Models are live and scanning...")
    
    cust_id = st.number_input("Enter Customer ID:", min_value=1001, max_value=1050)
    if st.button("Predict Next Purchase"):
        from analytics import predict_next_product
        model = predict_next_product(raw_data)
        last_price = raw_data[raw_data['CustomerID'] == cust_id]['Price'].iloc[-1]
        res = model.predict([[last_price]])
        st.balloons() # Creative success animation
        st.success(f"Customer {cust_id} is likely to buy: {res[0]}")

elif page == "📊 System Health":
    st.title("Model Evaluation Metrics")
    stats = get_performance_metrics(raw_data)
    st.json(stats) # Professional data breakdown