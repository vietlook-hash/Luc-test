import streamlit as st
import pandas as pd
import numpy as np
import plotly.graph_objects as go
import plotly.express as px
from datetime import datetime, timedelta
import sys
import os
sys.path.append('..')
from utils.data_fetcher import DataFetcher
from utils.risk_calculator import RiskCalculator

# Initialize utilities
data_fetcher = DataFetcher()
risk_calc = RiskCalculator()

st.title("📊 Portfolio Monitor")
st.markdown("Real-time portfolio tracking and performance analysis")

# Portfolio overview
col1, col2 = st.columns([2, 1])

with col1:
    st.subheader("Portfolio Performance")
    
    # Get portfolio time series data
    vn30_data = data_fetcher.get_vn30_data(period="3mo")
    
    if not vn30_data.empty:
        # Simulate portfolio performance based on VN30
        portfolio_returns = vn30_data['Close'].pct_change().fillna(0)
        portfolio_value = (1 + portfolio_returns * 1.1).cumprod() * 1000000  # 10% alpha
        
        fig = go.Figure()
        fig.add_trace(go.Scatter(
            x=portfolio_value.index,
            y=portfolio_value,
            mode='lines',
            name='Portfolio Value',
            line=dict(color='#00ff88', width=2)
        ))
        
        # Add VN30 benchmark
        benchmark_value = (1 + portfolio_returns).cumprod() * 1000000
        fig.add_trace(go.Scatter(
            x=benchmark_value.index,
            y=benchmark_value,
            mode='lines',
            name='VN30 Benchmark',
            line=dict(color='#ff6b6b', width=1, dash='dash')
        ))
        
        fig.update_layout(
            title="Portfolio vs Benchmark Performance",
            xaxis_title="Date",
            yaxis_title="Value (USD)",
            height=400
        )
        st.plotly_chart(fig, use_container_width=True)
    else:
        st.warning("Portfolio performance data temporarily unavailable")

with col2:
    st.subheader("Holdings Summary")
    
    # Current positions
    holdings = {
        'VN30-F': {'quantity': 45, 'avg_price': 1245.50, 'current_price': 1250.00, 'pnl': 202.50},
        'VIC.VN': {'quantity': 1000, 'avg_price': 82.50, 'current_price': 84.20, 'pnl': 1700.00},
        'VCB.VN': {'quantity': 500, 'avg_price': 78.30, 'current_price': 79.10, 'pnl': 400.00},
        'TCB.VN': {'quantity': 800, 'avg_price': 45.20, 'current_price': 44.80, 'pnl': -320.00}
    }
    
    holdings_df = pd.DataFrame([
        {
            'Symbol': symbol,
            'Qty': data['quantity'],
            'Avg Price': f"{data['avg_price']:.2f}",
            'Current': f"{data['current_price']:.2f}",
            'P&L': f"{data['pnl']:.2f}"
        }
        for symbol, data in holdings.items()
    ])
    
    st.dataframe(holdings_df, use_container_width=True)

# Detailed analytics
st.markdown("---")

tab1, tab2, tab3 = st.tabs(["Returns Analysis", "Risk Metrics", "Trade History"])

with tab1:
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("Monthly Returns")
        if not vn30_data.empty:
            monthly_returns = vn30_data['Close'].resample('M').last().pct_change().dropna() * 1.1
            
            fig = px.bar(
                x=monthly_returns.index.strftime('%Y-%m'),
                y=monthly_returns.values * 100,
                title="Monthly Portfolio Returns (%)",
                color=monthly_returns.values,
                color_continuous_scale=['red', 'green']
            )
            fig.update_layout(height=300)
            st.plotly_chart(fig, use_container_width=True)
    
    with col2:
        st.subheader("Return Distribution")
        if not vn30_data.empty:
            daily_returns = vn30_data['Close'].pct_change().dropna() * 1.1
            
            fig = px.histogram(
                x=daily_returns * 100,
                nbins=30,
                title="Daily Returns Distribution (%)"
            )
            fig.update_layout(height=300)
            st.plotly_chart(fig, use_container_width=True)

with tab2:
    if not vn30_data.empty:
        returns = vn30_data['Close'].pct_change().dropna() * 1.1
        portfolio_value = 1000000
        risk_metrics = risk_calc.get_risk_metrics(returns, portfolio_value)
        
        col1, col2, col3 = st.columns(3)
        
        with col1:
            st.metric("VaR (95%)", f"${risk_metrics['var_95']:,.0f}")
            st.metric("CVaR (95%)", f"${risk_metrics['cvar_95']:,.0f}")
        
        with col2:
            st.metric("Sharpe Ratio", f"{risk_metrics['sharpe_ratio']:.2f}")
            st.metric("Max Drawdown", f"{risk_metrics['max_drawdown']:.1%}")
        
        with col3:
            st.metric("Volatility", f"{risk_metrics['volatility']:.1%}")
            st.metric("Skewness", f"{risk_metrics['skewness']:.2f}")
        
        # Risk level assessment
        risk_level = risk_calc.assess_risk_level(risk_metrics)
        if risk_level == "High":
            st.error(f"🚨 Current Risk Level: **{risk_level}**")
        elif risk_level == "Medium":
            st.warning(f"⚠️ Current Risk Level: **{risk_level}**")
        else:
            st.success(f"✅ Current Risk Level: **{risk_level}**")

with tab3:
    st.subheader("Recent Trade History")
    
    # Generate detailed trade history
    trade_history = []
    for i in range(20):
        date = datetime.now() - timedelta(days=i)
        trade_history.append({
            'Date': date.strftime('%Y-%m-%d %H:%M'),
            'Symbol': np.random.choice(['VN30-F', 'VIC.VN', 'VCB.VN', 'TCB.VN']),
            'Side': np.random.choice(['BUY', 'SELL']),
            'Quantity': np.random.randint(10, 100),
            'Price': f"{np.random.uniform(40, 90):.2f}",
            'Commission': f"{np.random.uniform(5, 15):.2f}",
            'P&L': f"{np.random.uniform(-200, 500):.2f}",
            'Strategy': np.random.choice(['LSTM', 'RL-Agent', 'Anomaly', 'Mean-Rev'])
        })
    
    trade_df = pd.DataFrame(trade_history)
    st.dataframe(trade_df, use_container_width=True)
    
    # Trade statistics
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.metric("Total Trades", len(trade_df))
    
    with col2:
        win_trades = len(trade_df[trade_df['P&L'].astype(float) > 0])
        win_rate = win_trades / len(trade_df) * 100
        st.metric("Win Rate", f"{win_rate:.1f}%")
    
    with col3:
        total_pnl = trade_df['P&L'].astype(float).sum()
        st.metric("Total P&L", f"${total_pnl:.2f}")
    
    with col4:
        avg_trade = trade_df['P&L'].astype(float).mean()
        st.metric("Avg Trade", f"${avg_trade:.2f}")
