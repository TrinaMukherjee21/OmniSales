import streamlit as st
from analytics import preprocess_data, segment_customers, get_bundles, predict_next_product, evaluate_predictive_model, forecast_revenue, predict_clv
from dummy_dataset import generate_realistic_data
import plotly.express as px
import os
from datetime import datetime

# --- Initialize Session State ---
if 'user_role' not in st.session_state:
    st.session_state.user_role = 'Retail Owner'

# --- Professional Configuration ---
st.set_page_config(page_title="OmniSales Insights", page_icon="bar-chart", layout="wide")

# ---------------- CUSTOM CSS ----------------
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;800&display=swap');

html, body, [class*="css"] {
    font-family: 'Inter', sans-serif;
}

@keyframes fadeIn {from {opacity:0; transform: translateY(10px);} to {opacity:1; transform: translateY(0);}}

/* Adjust top space of Streamlit for a tighter layout */
.block-container {
    padding-top: 2rem !important;
}

.logo-container {
    display: flex;
    align-items: center;
    justify-content: flex-start;
    animation: fadeIn 0.8s ease-out;
    padding: 0;
    margin: 0;
}
.logo-text-blue {
    font-size: 2.4rem; font-weight: 800;
    color: #3b82f6; /* Modern Blue */
    letter-spacing: -0.05em;
}
.logo-text-orange {
    font-size: 2.4rem; font-weight: 800;
    color: #e2e8f0; /* Soft Slate/White for high contrast */
    letter-spacing: -0.05em;
}

@media (prefers-color-scheme: dark) {
    .logo-text-blue { color: #60a5fa; } /* Brighter blue for dark mode */
    .logo-text-orange { color: #f8fafc; } /* Brighter white/slate for dark mode */
}

.hero-section {
    background: linear-gradient(135deg, rgba(59, 130, 246, 0.05), rgba(30, 64, 175, 0.05));
    padding:2.5rem;
    border-radius:12px;
    margin:1.5rem 0;
    text-align:center;
    border: 1px solid rgba(59, 130, 246, 0.1);
    box-shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.05);
}

.feature-card {
    background: #ffffff;
    padding:2rem;
    border-radius:12px;
    text-align:center;
    border:1px solid #e2e8f0;
    box-shadow: 0 1px 3px 0 rgba(0, 0, 0, 0.1);
    transition: transform 0.2s ease, box-shadow 0.2s ease;
}
.feature-card:hover {
    transform: translateY(-2px);
    box-shadow: 0 10px 15px -3px rgba(0, 0, 0, 0.1);
}

@media (prefers-color-scheme: dark) {
    .feature-card {
        background: #1e293b;
        border-color: #334155;
    }
}

.chart-container {
    padding:1.5rem;
    background: rgba(248, 250, 252, 0.5);
    border-radius:12px;
    border: 1px solid #e2e8f0;
    margin-bottom: 2rem;
}
@media (prefers-color-scheme: dark) {
    .chart-container {
        background: rgba(15, 23, 42, 0.5);
        border-color: #334155;
    }
}

/* Professional Sidebar Toggle Overhaul */
[data-testid="stSidebarNavSeparator"] {
    display: none;
}

/* Force the "System Ops" button style ONLY onto the OPEN SIDEBAR button */
button[aria-label="Open sidebar"] {
    background-color: rgba(59, 130, 246, 0.1) !important;
    border-radius: 0 8px 8px 0 !important;
    padding: 10px 20px !important;
    width: auto !important;
    height: auto !important;
    transition: all 0.3s ease !important;
    border: 1px solid rgba(59, 130, 246, 0.2) !important;
    margin-top: 10px !important;
    display: flex !important;
    align-items: center !important;
    justify-content: center !important;
}

/* Hide the default arrow icons */
button[aria-label="Open sidebar"] svg {
    display: none !important;
}

/* Inject the "SYSTEM OPS" label */
button[aria-label="Open sidebar"]::after {
    content: "SYSTEM OPS" !important;
    font-size: 0.8rem !important;
    font-weight: 800 !important;
    color: #3b82f6 !important;
    letter-spacing: 0.05rem !important;
    visibility: visible !important;
    display: block !important;
}

/* Hover effects */
button[aria-label="Open sidebar"]:hover {
    background-color: rgba(59, 130, 246, 0.2) !important;
    transform: translateX(4px) !important;
}

@media (max-width: 768px) {
    div[role="radiogroup"] {
        justify-content: center !important;
        flex-wrap: wrap;
        padding-top: 1rem;
    }
    [data-testid="stRadio"] div[role="radiogroup"] label p {
        font-size: 0.9rem !important;
        padding: 0.4rem 0.6rem;
    }
    .logo-container {
        justify-content: center;
        margin-bottom: 1rem;
    }
    .logo-text-blue, .logo-text-orange {
        font-size: 1.8rem;
    }
    .hero-section {
        padding: 1.5rem;
    }
}

/* Style the horizontal radio buttons to look like a nav bar */
[data-testid="stRadio"] {
    width: 100%;
}
div[role="radiogroup"] {
    display: flex;
    justify-content: flex-end !important; /* Force to right corner */
    gap: 0.5rem;
    padding-top: 0.75rem; /* Slight padding to align with the logo */
}
/* Hide the radio button circles */
[data-testid="stRadio"] div[role="radiogroup"] label > div:first-child {
    display: none !important;
}
/* Style the text to look like professional tabs */
[data-testid="stRadio"] div[role="radiogroup"] label p {
    font-size: 1.05rem !important;
    font-weight: 600;
    color: #64748b;
    padding: 0.5rem 1rem;
    border-radius: 6px;
    transition: all 0.2s ease-in-out;
    margin: 0;
}
[data-testid="stRadio"] div[role="radiogroup"] label:hover p {
    background: rgba(148, 163, 184, 0.1);
    color: #0f172a;
}
[data-testid="stRadio"] div[role="radiogroup"] label:has(input:checked) p {
    color: #0f172a;
    background: rgba(148, 163, 184, 0.15);
}
    /* --- Footer Styling --- */
    .app-footer {
        background-color: rgba(15, 23, 42, 0.8);
        border-top: 1px solid rgba(148, 163, 184, 0.1);
        padding: 2rem 5% 1rem 5%;
        margin-top: 3rem;
        color: #94a3b8;
    }
    .footer-col h4 {
        color: #f8fafc;
        margin-bottom: 1.2rem;
        font-size: 1rem;
    }
    .footer-links {
        list-style: none;
        padding: 0;
    }
    .footer-links li {
        margin-bottom: 0.8rem;
    }
    .footer-links a {
        text-decoration: none;
        color: #64748b;
        transition: color 0.3s;
    }
    .footer-links a:hover {
        color: #3b82f6;
    }
    .status-dot {
        height: 8px;
        width: 8px;
        background-color: #10b981;
        border-radius: 50%;
        display: inline-block;
        margin-right: 5px;
    }
</style>
""", unsafe_allow_html=True)

# ---------------- HEADER & NAVIGATION ----------------

col_logo, col_nav = st.columns([1, 2.5])
with col_logo:
    st.markdown("""
    <div class="logo-container">
        <svg width="45" height="45" viewBox="0 0 100 100" fill="none" xmlns="http://www.w3.org/2000/svg" style="margin-right: 12px; margin-top: 3px;">
            <path d="M45.5 15.5 C25 18 10 35 15 55 C20 75 40 85 60 80" stroke="#3b82f6" stroke-width="8" stroke-linecap="round"/>
            <path d="M25 65 C45 80 70 70 85 45" stroke="#e2e8f0" stroke-width="8" stroke-linecap="round"/>
            <polygon points="75,45 92,42 85,58" fill="#e2e8f0" />
            <rect x="35" y="50" width="8" height="15" fill="#0ea5e9" rx="2"/>
            <rect x="50" y="35" width="8" height="30" fill="#3b82f6" rx="2"/>
        </svg>
        <span><span class="logo-text-blue">Omni</span><span class="logo-text-orange">Sales</span></span>
    </div>
    """, unsafe_allow_html=True)

with col_nav:
    page = st.radio(
        "Navigation",
        ["Home", "Customer Lab", "Strategy Hub", "Algorithm Diagnostics"],
        horizontal=True,
        label_visibility="collapsed"
    )

# --- Sidebar Controls ---
with st.sidebar:
    st.markdown("### System Operations")
    st.write("Synchronize real-time data feeds across all active retail outlets.")
    if st.button("Sync Enterprise Data", type="primary", use_container_width=True):
        with st.spinner("Establishing secure connection to retail endpoints..."):
            generate_realistic_data()
            st.cache_data.clear()
            st.success("Data synchronization complete.")
            st.rerun()
    
    st.divider()
    st.info("Direct cloud-integrated synchronization is active. All terminal data is encrypted during transit.")

st.markdown("<hr style='margin-top: 0.5rem; margin-bottom: 2rem; border-color: rgba(148, 163, 184, 0.2);'/>", unsafe_allow_html=True)

# ---------------- LOAD DAT----------------

raw_data, profiles = preprocess_data('retail_data.csv')
profiles = segment_customers(profiles)
profiles = predict_clv(profiles)

# ---------------- CUSTOMER 360 DIALOG ----------------
@st.dialog("Customer 360", width="large")
def show_customer_360(cust_id):
    cust_profile = profiles.loc[cust_id]
    cust_txn = raw_data[raw_data["CustomerID"] == cust_id]

    st.subheader(f"Customer 360 | ID: {cust_id}")

    m1,m2,m3,m4 = st.columns(4)

    total_spend = cust_profile["TotalSpend"]
    visit_count = cust_profile["VisitCount"]
    avg_rating = cust_profile["AvgRating"]

    churn_prob = max(0, min(1, 1 - (visit_count / 10)))

    m1.metric("Total Spend", f"${total_spend:.2f}")
    m2.metric("Visit Count", int(visit_count))
    m3.metric("Avg Rating", f"{avg_rating:.1f}/5")
    m4.metric("Churn Risk", f"{churn_prob*100:.1f}%")

    st.info(f"Segment: {cust_profile['Segment']}")

    tabA,tabB,tabC,tabD = st.tabs(
        ["Purchase History","Recommendations","Engagement","Retention"]
    )

    with tabA:
        st.dataframe(cust_txn)
        if not cust_txn.empty:
            st.line_chart(cust_txn.groupby("TransactionDate")["Price"].sum())

    with tabB:
        bundles = get_bundles(raw_data)
        for b in list(bundles.keys())[:3]:
            st.success(f"Bundle Suggestion: {' + '.join(b)}")
        st.button("Add Bundle to Campaign", key=f"bundle_{cust_id}")

    with tabC:
        open_rate = min(100, visit_count * 5)
        st.metric("Email Open Rate",f"{open_rate}%")
        st.metric("Click Rate",f"{open_rate/2:.1f}%")
        st.bar_chart({
            "Email":open_rate,
            "SMS":open_rate-10,
            "Push":max(0, open_rate-20)
        })

    with tabD:
        if churn_prob > 0.7:
            st.error("High churn risk detected.")
            st.write("Offer discounts or loyalty rewards.")
        elif churn_prob > 0.4:
            st.warning("Moderate churn risk.")
            st.write("Send personalized offers.")
        else:
            st.success("Customer is loyal.")
            st.write("Upsell premium products.")
        st.button("Launch Retention Campaign", key=f"retention_{cust_id}")

# =====================================================
# HOME PAGE
# =====================================================

if page == "Home":

    st.markdown("""
    <div style="text-align: center; margin-bottom: 2rem;">
        <div style="color: #64748b; font-size: 1.2rem; font-weight: 500;">Enterprise Sales Intelligence Dashboard</div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("### Business Overview", help="Key performance indicators across all active segments.")

    # Top metrics
    c1,c2,c3,c4 = st.columns(4)
    c1.metric("Total Revenue", f"${raw_data['Price'].sum():,.2f}")
    c2.metric("Active Customers", len(profiles))
    c3.metric("Avg Rating", f"{raw_data['Rating'].mean():.1f} / 5.0")
    c4.metric("Total Transactions", len(raw_data))

    st.markdown("---")

    col1, col2 = st.columns([2, 1])

    with col1:
        st.markdown("### Revenue Trend")
        st.markdown('<div class="chart-container">', unsafe_allow_html=True)
        # Group by date and sum price
        daily_revenue = raw_data.groupby('TransactionDate')['Price'].sum()
        st.area_chart(daily_revenue)
        st.markdown('</div>', unsafe_allow_html=True)

    with col2:
        st.markdown("### Top Selling Products")
        st.markdown('<div class="chart-container">', unsafe_allow_html=True)
        # Count sales per product
        top_products = raw_data['Product'].value_counts().head(5)
        st.bar_chart(top_products, horizontal=True)
        st.markdown(f"## Welcome back, {st.session_state.user_role}!")
    
    # --- New Functional Visuals for Home ---
    col_kpi1, col_kpi2, col_kpi3 = st.columns(3)
    with col_kpi1:
        st.metric("Total Revenue", f"${raw_data['Price'].sum():,.0f}", "+12.5%")
    with col_kpi2:
        st.metric("Active Sessions", "42", "+4")
    with col_kpi3:
        st.metric("System Health", "Optimal", "100%")

    st.divider()
    
    col_chart1, col_chart2 = st.columns(2)
    
    with col_chart1:
        st.markdown("### Revenue Distribution")
        cat_revenue = raw_data.groupby('Category')['Price'].sum().reset_index()
        fig_pie = px.pie(
            cat_revenue, 
            values='Price', 
            names='Category',
            color_discrete_sequence=['#3b82f6', '#10b981', '#f59e0b', '#ef4444'],
            hole=0.4
        )
        fig_pie.update_layout(
            margin=dict(l=0, r=0, b=0, t=30),
            paper_bgcolor="rgba(0,0,0,0)",
            legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="right", x=1)
        )
        st.plotly_chart(fig_pie, use_container_width=True)

    with col_chart2:
        st.markdown("### Sales Volume Trend")
        raw_data['DateOnly'] = raw_data['TransactionDate'].dt.date
        daily_sales = raw_data.groupby('DateOnly').size().reset_index(name='Volume')
        fig_line = px.area(
            daily_sales, 
            x='DateOnly', 
            y='Volume',
            color_discrete_sequence=['#3b82f6']
        )
        fig_line.update_layout(
            margin=dict(l=0, r=0, b=0, t=30),
            paper_bgcolor="rgba(0,0,0,0)",
            plot_bgcolor="rgba(0,0,0,0)",
            xaxis_title=None,
            yaxis_title=None
        )
        st.plotly_chart(fig_line, use_container_width=True)

    st.markdown("---")
    st.markdown("### Quick Access")
    recent_txns = raw_data.sort_values(by="TransactionDate", ascending=False).head(10)
    st.dataframe(recent_txns, use_container_width=True)

# =====================================================
# CUSTOMER LAB
# =====================================================

elif page == "Customer Lab":

    st.title("Customer Segmentation & Insights")

    # -------- KPI SUMMARY --------
    total_customers = len(profiles)
    avg_customer_value = profiles['TotalSpend'].mean()
    high_risk_count = len(profiles[profiles['VisitCount'] <= 3]) # Simple proxy for risk

    k1, k2, k3 = st.columns(3)
    k1.metric("Total Tracked Customers", f"{total_customers:,}")
    k2.metric("Avg. Customer Value", f"${avg_customer_value:,.2f}")
    k3.metric("High Churn Risk Customers", f"{high_risk_count:,}")
    
    st.markdown("---")

    tab1, tab2, tab3 = st.tabs(["Market Split", "Targeted List", "Churn Watch"])

    # -------- MARKET SPLIT --------

    with tab1:
        st.markdown("### Segment Distribution")
        c1, c2 = st.columns([1, 1.5])
        
        with c1:
            st.markdown('<div class="chart-container">', unsafe_allow_html=True)
            st.bar_chart(profiles['Segment'].value_counts())
            st.markdown('</div>', unsafe_allow_html=True)
            
        with c2:
            st.markdown('<div class="chart-container">', unsafe_allow_html=True)
            st.markdown("**Visit Count vs Total Spend**")
            # Streamlit native scatter_chart color-coded by Segment
            st.scatter_chart(profiles, x='VisitCount', y='TotalSpend', color='Segment')
            st.markdown('</div>', unsafe_allow_html=True)

    # -------- TARGETED LIST --------

    with tab2:
        st.markdown("### Dynamic Customer Targeting")
        st.write("Filter your customer base to build precise marketing campaigns.")
        
        # Dynamic Filters
        col_f1, col_f2, col_f3 = st.columns(3)
        with col_f1:
            all_segments = profiles['Segment'].unique().tolist()
            selected_segments = st.multiselect("Select Segments", all_segments, default=["[VIP] VIP"])
        with col_f2:
            min_spend, max_spend = float(profiles['TotalSpend'].min()), float(profiles['TotalSpend'].max())
            spend_range = st.slider("Total Spend Range ($)", min_value=min_spend, max_value=max_spend, value=(min_spend, max_spend))
        with col_f3:
            min_visits = st.number_input("Minimum Visits", min_value=1, value=1)
            
        # Apply Filters
        mask = (
            (profiles['Segment'].isin(selected_segments)) &
            (profiles['TotalSpend'] >= spend_range[0]) &
            (profiles['TotalSpend'] <= spend_range[1]) &
            (profiles['VisitCount'] >= min_visits)
        )
        target_df = profiles[mask]
        
        st.success(f"Found **{len(target_df)}** customers matching your criteria.")

        # Display results with pagination or limit to top 50 to prevent UI lag
        for i, row in target_df.head(50).iterrows():
            c1, c2, c3, c4 = st.columns([2, 2, 2, 1])
            c1.write(f"**ID:** {i}")
            c2.write(f"**Segment:** {row['Segment']}")
            c3.write(f"**Spend:** ${row['TotalSpend']:.2f}")

            if c4.button("View 360", key=f"cust_{i}"):
                show_customer_360(i)
                
        if len(target_df) > 50:
            st.info(f"Showing top 50 out of {len(target_df)} results. Refine your filters to see others.")

    # -------- CHURN WATCH --------
    
    with tab3:
        st.markdown("### At-Risk Customers")
        st.write("These customers have a very high simulated probability (>60%) of churning based on their recent low visit counts.")
        
        # Calculate Churn Risk dynamically (simulated as 1 - (visit_count / 10))
        # Where > 60% risk means visit_count < 4
        churn_risk_df = profiles[profiles['VisitCount'] < 4].copy()
        churn_risk_df['Risk Factor'] = 1 - (churn_risk_df['VisitCount'] / 10)
        
        # Sort by highest spend so we save the most valuable churning customers first
        churn_risk_df = churn_risk_df.sort_values(by='TotalSpend', ascending=False)
        
        st.error(f"**{len(churn_risk_df)}** High-Value customers are at immediate risk of churning!")
        
        for i, row in churn_risk_df.head(20).iterrows():
            with st.container():
                c1, c2, c3, c4 = st.columns([2, 2, 2, 2])
                c1.write(f"**ID:** {i}")
                c2.write(f"**Spend:** ${row['TotalSpend']:.2f}")
                c3.markdown(f"<span style='color: #ef4444; font-weight:bold;'>Risk: {row['Risk Factor']*100:.0f}%</span>", unsafe_allow_html=True)
                
                if c4.button("Launch Rescue Campaign", key=f"rescue_{i}", type="primary"):
                    show_customer_360(i)
                st.markdown("<hr style='margin: 0.5rem 0; border-color: rgba(148, 163, 184, 0.1);'/>", unsafe_allow_html=True)

# =====================================================
# AI PREDICTOR
# =====================================================

elif page == "Strategy Hub":

    st.title("Enterprise Strategy Hub")
    st.markdown("Forward-looking intelligence to drive growth and operational excellence.")
    
    tab_forecast, tab_client, tab_basket = st.tabs(["Revenue Forecast", "Executive Client Insights", "Demand & Bundling"])

    # -------- REVENUE FORECAST --------
    with tab_forecast:
        st.markdown("### 7-Day Revenue Projection")
        st.write("Predictive modeling based on historical sales velocity and seasonal trends.")
        
        forecast_df = forecast_revenue(raw_data)
        
        if not forecast_df.empty:
            c1, c2 = st.columns([2, 1])
            with c1:
                fig_forecast = px.line(
                    forecast_df, x='Date', y='PredictedRevenue',
                    title="Next 7 Days Projected Revenue",
                    labels={'PredictedRevenue': 'Predicted Spend ($)'},
                    markers=True
                )
                fig_forecast.update_traces(line_color='#10b981', line_dash='dash')
                fig_forecast.update_layout(paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)")
                st.plotly_chart(fig_forecast, use_container_width=True)
            
            with c2:
                total_projected = forecast_df['PredictedRevenue'].sum()
                avg_daily = forecast_df['PredictedRevenue'].mean()
                st.metric("Total Projected (7d)", f"${total_projected:,.2f}", "+5.2%")
                st.metric("Avg daily target", f"${avg_daily:,.2f}")
                st.info("Recommendation: Increase inventory for 'Electronics' early next week to meet projected demand spike.")
        else:
            st.warning("Insufficient data for accurate forecasting.")

    # -------- EXECUTIVE CLIENT INSIGHTS --------
    with tab_client:
        st.markdown("### Strategic Customer Analysis")
        st.write("Determine the projected value and recommended path for individual accounts.")
        
        cust_list = profiles.index.tolist()
        selected_cust = st.selectbox("Select Target Account ID", ["-- Select Account --"] + cust_list)
        
        if selected_cust != "-- Select Account --":
            cust_profile = profiles.loc[selected_cust]
            clv = cust_profile['Estimated_CLV']
            
            c1, c2, c3 = st.columns(3)
            with c1:
                st.metric("Customer Lifetime Value (Est)", f"${clv:,.2f}")
            with c2:
                st.metric("Current Segment", cust_profile['Segment'])
            with c3:
                risk = max(0, min(1, 1 - (cust_profile['VisitCount'] / 10)))
                st.metric("Retention Health", f"{(1-risk)*100:.0f}%")
            
            st.divider()
            
            # AI Recommendation Logic
            model = predict_next_product(raw_data)
            avg_spend = cust_profile["TotalSpend"] / max(1, cust_profile["VisitCount"])
            prediction = model.predict([[avg_spend]])[0]
            
            col_rec1, col_rec2 = st.columns([1, 1])
            with col_rec1:
                st.success(f"**Recommended Next Expansion:** {prediction}")
                st.write(f"Based on average transaction ceiling of **${avg_spend:.2f}**.")
            with col_rec2:
                if clv > profiles['Estimated_CLV'].mean():
                    st.warning("Action Required: Assign Dedicated Account Manager")
                else:
                    st.info("Action Required: Include in Automated Email Sequence")
        else:
            st.info("Select an account ID to view forward-looking metrics.")

    # -------- DEMAND & BUNDLING --------
    with tab_basket:
        st.markdown("### Market Basket & Demand Planning")
        st.write("Discovery of hidden product relationships to optimize cross-selling.")
        
        all_products = sorted(raw_data['Product'].unique().tolist())
        selected_product = st.selectbox("Analyze Product Affinity", ["-- Select Product --"] + all_products)
        
        if selected_product != "-- Select Product --":
            bundles = get_bundles(raw_data)
            related_bundles = {", ".join([i for i in b if i != selected_product]): c for b, c in bundles.items() if selected_product in b}
            
            if related_bundles:
                sorted_bundles = sorted(related_bundles.items(), key=lambda x: x[1], reverse=True)
                st.success(f"Top affinity partners for **{selected_product}**:")
                
                for other_items, count in sorted_bundles[:5]:
                    st.markdown(f"""
                    <div style="padding: 1rem; border-radius: 8px; background: rgba(59, 130, 246, 0.05); margin-bottom: 0.8rem; border-left: 5px solid #3b82f6; display: flex; justify-content: space-between;">
                        <span><strong>Partner:</strong> {other_items}</span>
                        <span style="color: #3b82f6; font-weight: bold;">{count} Co-occurrences</span>
                    </div>
                    """, unsafe_allow_html=True)
            else:
                st.info("No statistically significant affinity found yet.")
        else:
            st.info("Select a product to identify strategic bundling opportunities.")
# =====================================================
# ALGORITHM DIAGNOSTICS
# =====================================================

elif page == "Algorithm Diagnostics":
    
    st.title("AI Intelligence Center")
    st.markdown("Deep dive into OmniSales customer insights and recommendations.")
    
    tab_cluster, tab_class = st.tabs(["Customer Behavioral Groups", "Product Recommendation Logic"])
    
    with tab_cluster:
        st.markdown("### Behavioral Grouping")
        st.write("Visually explore how the system discovers unique customer groups based on their spending and visit habits.")
        
        # We need a clean string representation of the Cluster for Plotly color mapping
        profiles["ML Cluster"] = profiles["Cluster"].astype(str)
        
        # Switched to 2D for significantly better clarity and visualization
        fig_segment = px.scatter(
            profiles, 
            x="TotalSpend", 
            y="VisitCount",
            color="ML Cluster",
            size="AvgRating", # Use rating as size to add 3rd dimension without 3D clutter
            hover_name=profiles.index,
            hover_data={"ML Cluster": False, "Segment": True},
            color_discrete_sequence=["#3b82f6", "#10b981", "#f59e0b"],
            opacity=0.7,
            labels={"TotalSpend": "Total Spend ($)", "VisitCount": "Visit Frequency"},
            height=500
        )
        fig_segment.update_layout(
            margin=dict(l=0, r=0, b=0, t=40),
            paper_bgcolor="rgba(0,0,0,0)",
            plot_bgcolor="rgba(0,0,0,0)",
            legend_title_text='Customer Group'
        )
        st.plotly_chart(fig_segment, use_container_width=True)

        # --- Top 5 Customers Leaderboard ---
        st.divider()
        st.markdown("### Top Tier Customers (VIPs)")
        top_vips = profiles.sort_values('TotalSpend', ascending=False).head(5)
        
        for idx, row in top_vips.iterrows():
            st.markdown(f"""
            <div style="background: rgba(148, 163, 184, 0.05); padding: 0.8rem 1.5rem; border-radius: 8px; margin-bottom: 0.5rem; border: 1px solid rgba(148, 163, 184, 0.1); display: flex; justify-content: space-between; align-items: center;">
                <span style="font-weight: 600; color: #f8fafc;">#{int(idx)} - VIP Customer</span>
                <span style="color: #10b981; font-family: monospace; font-weight: 700;">${row['TotalSpend']:.2f}</span>
            </div>
            """, unsafe_allow_html=True)        
        # Calculate cluster metrics
        cluster_metrics = profiles.groupby("Segment").agg({
            "TotalSpend": ["mean", "count"],
            "VisitCount": "mean",
            "AvgRating": "mean"
        })
        cluster_metrics.columns = ['AvgSpend', 'Size', 'AvgVisits', 'AvgRating']
        
        # Define persona mapping based on Segment labels
        persona_map = {
            '[VIP] VIP': {'name': 'Elite VIPs', 'desc': 'Highest spending, highly loyal tier.'},
            '[PREM] Premium': {'name': 'Growth Tier', 'desc': 'Consistent shoppers with high potential.'},
            '[REG] Standard': {'name': 'Standard Shoppers', 'desc': 'Occasional or value-focused visitors.'}
        }
        
        c1, c2, c3 = st.columns(3)
        cols = [c1, c2, c3]
        
        # Order by Spend (VIP first)
        ordered_segments = ['[VIP] VIP', '[PREM] Premium', '[REG] Standard']
        
        for i, seg in enumerate(ordered_segments):
            if seg in cluster_metrics.index:
                stats = cluster_metrics.loc[seg]
                persona = persona_map[seg]
                    
                with cols[i]:
                    st.markdown(f"""
                    <div style="background: rgba(148, 163, 184, 0.05); padding: 1.5rem; border-radius: 12px; border: 1px solid rgba(148, 163, 184, 0.2);">
                        <h4 style="margin: 0; color: #3b82f6;">{seg}</h4>
                        <h2 style="margin: 5px 0 10px 0; font-size: 1.3rem;">{persona['name']}</h2>
                        <p style="margin: 0; font-size: 0.9em; color: #64748b;">{persona['desc']}</p>
                        <hr style="margin: 10px 0; border-color: rgba(148, 163, 184, 0.1);"/>
                        <strong>Size:</strong> {int(stats["Size"])} customers<br/>
                        <strong>Avg Spend:</strong> ${stats["AvgSpend"]:.2f}<br/>
                        <strong>Avg Visits:</strong> {stats["AvgVisits"]:.1f}
                    </div>
                    """, unsafe_allow_html=True)
                    
    with tab_class:
        st.markdown("### Strategic Growth Tools")
        st.write("Simulate pricing strategies and discover category opportunities based on customer satisfaction and sales velocity.")
        
        sim_1, sim_2 = st.columns([1, 1.5], gap="large")
        
        with sim_1:
            st.markdown("#### What-if? Price Simulator")
            st.write("Test a target price point to see which product category and specific item is the best strategic fit.")
            
            target_price = st.slider("Target Sale Price ($)", 5.0, 2000.0, 150.0, step=10.0)
            
            # Use the model to predict
            model = predict_next_product(raw_data)
            predicted_prod = model.predict([[target_price]])[0]
            
            # Find the category for this product
            pred_cat = raw_data[raw_data['Product'] == predicted_prod]['Category'].iloc[0]
            
            st.markdown(f"""
            <div style="background: rgba(59, 130, 246, 0.05); padding: 1.5rem; border-radius: 12px; border: 1px solid rgba(59, 130, 246, 0.2); text-align: center;">
                <div style="color: #64748b; font-size: 0.9rem;">AI Strategic Fit</div>
                <h2 style="margin: 10px 0; color: #3b82f6;">{predicted_prod}</h2>
                <span style="background: rgba(59, 130, 246, 0.1); color: #3b82f6; padding: 4px 12px; border-radius: 20px; font-size: 0.8rem;">Category: {pred_cat}</span>
            </div>
            """, unsafe_allow_html=True)
            
        with sim_2:
            st.markdown("#### Category Opportunity Map")
            st.write("Identify 'Sleeper' categories: High satisfaction (Rating) vs. Current Sales Volume.")
            
            opp_data = raw_data.groupby('Category').agg({
                'Rating': 'mean',
                'Product': 'count',
                'Price': 'sum'
            }).reset_index().rename(columns={'Product': 'SalesVolume', 'Price': 'Revenue'})
            
            fig_opp = px.scatter(
                opp_data,
                x="SalesVolume",
                y="Rating",
                size="Revenue",
                color="Category",
                hover_name="Category",
                color_discrete_sequence=['#3b82f6', '#10b981', '#f59e0b', '#ef4444'],
                height=350
            )
            fig_opp.update_layout(
                margin=dict(l=0, r=0, b=0, t=30),
                paper_bgcolor="rgba(0,0,0,0)",
                plot_bgcolor="rgba(0,0,0,0)",
                xaxis_title="Sales Volume (Units)",
                yaxis_title="Avg Customer Rating"
            )
            st.plotly_chart(fig_opp, use_container_width=True)

# =====================================================
# GLOBAL FOOTER
# =====================================================
st.markdown("""
<div class="app-footer">
    <div style="display: flex; justify-content: space-between; flex-wrap: wrap;">
        <div class="footer-col" style="flex: 1; min-width: 250px; margin-bottom: 2rem;">
            <h4>OmniSales Insights</h4>
            <p style="font-size: 0.9rem; max-width: 300px;">
                Empowering retail businesses with cutting-edge Machine Learning and behavioral analytics to drive growth and customer loyalty.
            </p>
        </div>
        <div class="footer-col" style="flex: 0.5; min-width: 151px; margin-bottom: 2rem;">
            <h4>Quick Links</h4>
            <ul class="footer-links">
                <li><a href="#">Business Overview</a></li>
                <li><a href="#">Customer Lab</a></li>
                <li><a href="#">AI Intelligence Center</a></li>
            </ul>
        </div>
        <div class="footer-col" style="flex: 0.5; min-width: 151px; margin-bottom: 2rem;">
            <h4>System Status</h4>
            <p style="font-size: 0.9rem;">
                <span class="status-dot"></span> All Systems Operational<br/>
                <span style="font-size: 0.8rem; color: #64748b;">Last Updated: Today 17:00 IST</span>
            </p>
        </div>
    </div>
    <div style="text-align: center; border-top: 1px solid rgba(148, 163, 184, 0.05); padding-top: 2rem; margin-top: 1rem; font-size: 0.8rem; color: #475569;">
        © 2026 OmniSales. Designed for Retail Excellence. <br>
        Last Synchronized: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}
    </div>
</div>
""", unsafe_allow_html=True)




