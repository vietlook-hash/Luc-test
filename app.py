import streamlit as st
import pandas as pd
import numpy as np
import plotly.graph_objects as go
import plotly.express as px
from datetime import datetime, timedelta
import yfinance as yf
from utils.data_fetcher import DataFetcher
from utils.risk_calculator import RiskCalculator
from utils.strategy_analyzer import StrategyAnalyzer

# Page configuration
st.set_page_config(
    page_title="AI Trading Analytics Dashboard",
    page_icon="📈",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Initialize utilities
@st.cache_resource
def init_components():
    data_fetcher = DataFetcher()
    risk_calc = RiskCalculator()
    strategy_analyzer = StrategyAnalyzer()
    return data_fetcher, risk_calc, strategy_analyzer

data_fetcher, risk_calc, strategy_analyzer = init_components()

# Sidebar navigation
st.sidebar.title("🎯 AI Trading Dashboard")
st.sidebar.markdown("---")

page = st.sidebar.selectbox(
    "Navigate to:",
    ["Dashboard Overview", "Portfolio Monitor", "Risk Management", "Strategy Performance", "Automation Tracker"]
)

# Main dashboard overview
if page == "Dashboard Overview":
    st.title("AI Trading Analytics & Risk Management Dashboard")
    st.markdown("*Real-time monitoring for VN30 futures, equities, and automated operations*")
    
    # Key metrics row
    col1, col2, col3, col4 = st.columns(4)
    
    # Fetch current portfolio data
    portfolio_data = data_fetcher.get_portfolio_summary()
    
    with col1:
        st.metric(
            label="Portfolio Value",
            value=f"${portfolio_data.get('total_value', 0):,.2f}",
            delta=f"{portfolio_data.get('daily_change_pct', 0):.2f}%"
        )
    
    with col2:
        st.metric(
            label="Daily P&L",
            value=f"${portfolio_data.get('daily_pnl', 0):,.2f}",
            delta=f"{portfolio_data.get('daily_pnl_pct', 0):.2f}%"
        )
    
    with col3:
        st.metric(
            label="VaR (95%)",
            value=f"${portfolio_data.get('var_95', 0):,.2f}",
            delta=f"Risk Level: {portfolio_data.get('risk_level', 'Medium')}"
        )
    
    with col4:
        st.metric(
            label="Active Strategies",
            value=portfolio_data.get('active_strategies', 0),
            delta=f"Performance: {portfolio_data.get('avg_strategy_performance', 0):.1f}%"
        )
    
    st.markdown("---")
    
    # Charts row
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("VN30 Futures Performance")
        vn30_data = data_fetcher.get_vn30_data()
        if not vn30_data.empty:
            fig = go.Figure()
            fig.add_trace(go.Candlestick(
                x=vn30_data.index,
                open=vn30_data['Open'],
                high=vn30_data['High'],
                low=vn30_data['Low'],
                close=vn30_data['Close'],
                name="VN30"
            ))
            fig.update_layout(height=400, xaxis_rangeslider_visible=False)
            st.plotly_chart(fig, use_container_width=True)
        else:
            st.info("VN30 data unavailable. Check market hours or connection.")
    
    with col2:
        st.subheader("Portfolio Allocation")
        allocation_data = data_fetcher.get_allocation_data()
        if allocation_data:
            fig = px.pie(
                values=list(allocation_data.values()),
                names=list(allocation_data.keys()),
                title="Current Asset Allocation"
            )
            fig.update_layout(height=400)
            st.plotly_chart(fig, use_container_width=True)
        else:
            st.info("Portfolio allocation data not available.")
    
    # Recent activities
    st.subheader("Recent Trading Activities")
    recent_trades = data_fetcher.get_recent_trades()
    if not recent_trades.empty:
        st.dataframe(recent_trades, use_container_width=True)
    else:
        st.info("No recent trading activities to display.")
    
    # Alerts section
    st.subheader("🚨 Active Alerts")
    alerts = data_fetcher.get_active_alerts()
    if alerts:
        for alert in alerts:
            if alert['severity'] == 'high':
                st.error(f"**{alert['type']}**: {alert['message']}")
            elif alert['severity'] == 'medium':
                st.warning(f"**{alert['type']}**: {alert['message']}")
            else:
                st.info(f"**{alert['type']}**: {alert['message']}")
    else:
        st.success("No active alerts. All systems operating normally.")

elif page == "Portfolio Monitor":
    exec(open('pages/portfolio_monitor.py').read())

elif page == "Risk Management":
    exec(open('pages/risk_management.py').read())

elif page == "Strategy Performance":
    exec(open('pages/strategy_performance.py').read())

elif page == "Automation Tracker":
    exec(open('pages/automation_tracker.py').read())

# Footer
st.sidebar.markdown("---")
st.sidebar.markdown("**AI Wealth System** v2.0")
st.sidebar.markdown(f"Last updated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
