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

st.title("⚠️ Risk Management")
st.markdown("Advanced risk monitoring and position sizing tools")

# Risk dashboard
col1, col2, col3 = st.columns(3)

# Get current portfolio data for risk calculations
vn30_data = data_fetcher.get_vn30_data(period="3mo")

if not vn30_data.empty:
    returns = vn30_data['Close'].pct_change().dropna() * 1.1  # Simulated portfolio returns
    portfolio_value = 1000000
    risk_metrics = risk_calc.get_risk_metrics(returns, portfolio_value)
else:
    portfolio_value = 1000000
    risk_metrics = risk_calc._get_fallback_risk_metrics()
    
    with col1:
        st.subheader("Value at Risk")
        var_95 = risk_metrics['var_95']
        var_99 = risk_metrics['var_99']
        
        st.metric("VaR (95%)", f"${var_95:,.0f}")
        st.metric("VaR (99%)", f"${var_99:,.0f}")
        
        # VaR visualization
        fig = go.Figure()
        fig.add_trace(go.Indicator(
            mode = "gauge+number",
            value = var_95/portfolio_value*100,
            domain = {'x': [0, 1], 'y': [0, 1]},
            title = {'text': "VaR (95%) %"},
            gauge = {
                'axis': {'range': [None, 10]},
                'bar': {'color': "darkblue"},
                'steps': [
                    {'range': [0, 2], 'color': "lightgray"},
                    {'range': [2, 5], 'color': "gray"},
                    {'range': [5, 10], 'color': "red"}],
                'threshold': {
                    'line': {'color': "red", 'width': 4},
                    'thickness': 0.75,
                    'value': 5}}))
        fig.update_layout(height=250)
        st.plotly_chart(fig, use_container_width=True)
    
    with col2:
        st.subheader("Expected Shortfall")
        cvar_95 = risk_metrics['cvar_95']
        cvar_99 = risk_metrics['cvar_99']
        
        st.metric("CVaR (95%)", f"${cvar_95:,.0f}")
        st.metric("CVaR (99%)", f"${cvar_99:,.0f}")
        
        # CVaR vs VaR comparison
        comparison_data = {
            'Risk Measure': ['VaR (95%)', 'CVaR (95%)', 'VaR (99%)', 'CVaR (99%)'],
            'Amount': [var_95, cvar_95, var_99, cvar_99]
        }
        
        fig = px.bar(
            comparison_data,
            x='Risk Measure',
            y='Amount',
            title="Risk Measures Comparison"
        )
        fig.update_layout(height=250)
        st.plotly_chart(fig, use_container_width=True)
    
    with col3:
        st.subheader("Risk Level Assessment")
        risk_level = risk_calc.assess_risk_level(risk_metrics)
        
        if risk_level == "High":
            st.error(f"🚨 **{risk_level} Risk**")
            st.error("Immediate action required")
        elif risk_level == "Medium":
            st.warning(f"⚠️ **{risk_level} Risk**")
            st.warning("Monitor closely")
        else:
            st.success(f"✅ **{risk_level} Risk**")
            st.success("Within acceptable limits")
        
        # Risk breakdown
        st.markdown("**Risk Components:**")
        st.write(f"• Volatility: {risk_metrics['volatility']:.1%}")
        st.write(f"• Max Drawdown: {risk_metrics['max_drawdown']:.1%}")
        st.write(f"• Sharpe Ratio: {risk_metrics['sharpe_ratio']:.2f}")

# Position sizing calculator
st.markdown("---")
st.subheader("Position Sizing Calculator")

col1, col2 = st.columns(2)

with col1:
    st.markdown("**Kelly Criterion Calculator**")
    
    win_prob = st.slider("Win Probability", 0.0, 1.0, 0.65, 0.01)
    avg_win = st.number_input("Average Win (%)", value=2.5, step=0.1)
    avg_loss = st.number_input("Average Loss (%)", value=-1.8, step=0.1)
    
    kelly_fraction = risk_calc.calculate_kelly_criterion(win_prob, avg_win, abs(avg_loss))
    
    st.metric("Kelly Fraction", f"{kelly_fraction:.1%}")
    st.metric("Recommended Position", f"${portfolio_value * kelly_fraction:,.0f}")
    
    if kelly_fraction > 0.2:
        st.warning("⚠️ High Kelly fraction - consider reducing position size")
    elif kelly_fraction < 0.05:
        st.info("ℹ️ Low Kelly fraction - strategy may not be profitable")

with col2:
    st.markdown("**Risk-Based Position Sizing**")
    
    risk_per_trade = st.slider("Risk per Trade (%)", 0.5, 5.0, 2.0, 0.1) / 100
    entry_price = st.number_input("Entry Price", value=1250.0, step=1.0)
    stop_loss = st.number_input("Stop Loss", value=1225.0, step=1.0)
    
    position_size = risk_calc.calculate_position_size(
        portfolio_value, risk_per_trade, entry_price, stop_loss
    )
    
    if position_size > 0:
        st.metric("Position Size", f"{position_size:.0f} units")
        st.metric("Position Value", f"${position_size * entry_price:,.0f}")
        st.metric("Risk Amount", f"${portfolio_value * risk_per_trade:,.0f}")
    else:
        st.error("Invalid position parameters")

# Risk monitoring alerts
st.markdown("---")
st.subheader("Risk Monitoring & Alerts")

# Current risk status
alerts = []

if risk_metrics['var_95'] > portfolio_value * 0.05:  # 5% threshold
    alerts.append({
        'level': 'error',
        'message': f"VaR exceeds 5% threshold: ${risk_metrics['var_95']:,.0f}"
    })

if risk_metrics['max_drawdown'] > 0.15:  # 15% threshold
    alerts.append({
        'level': 'warning',
        'message': f"Max drawdown exceeds 15%: {risk_metrics['max_drawdown']:.1%}"
    })

if risk_metrics['sharpe_ratio'] < 1.0:
    alerts.append({
        'level': 'info',
        'message': f"Sharpe ratio below 1.0: {risk_metrics['sharpe_ratio']:.2f}"
    })

if not alerts:
    st.success("✅ All risk metrics within acceptable limits")
else:
    for alert in alerts:
        if alert['level'] == 'error':
            st.error(f"🚨 {alert['message']}")
        elif alert['level'] == 'warning':
            st.warning(f"⚠️ {alert['message']}")
        else:
            st.info(f"ℹ️ {alert['message']}")

# Risk correlation matrix
st.markdown("---")
st.subheader("Asset Correlation Matrix")

# Simulate correlation data
equity_data = data_fetcher.get_equity_data(period="3mo")
if equity_data:
    correlation_data = {}
    
    for symbol, data in equity_data.items():
        if not data.empty:
            correlation_data[symbol.replace('.VN', '')] = data['Close'].pct_change().dropna()
    
    if correlation_data:
        corr_df = pd.DataFrame(correlation_data).corr()
        
        fig = px.imshow(
            corr_df,
            text_auto=True,
            aspect="auto",
            title="Asset Correlation Matrix",
            color_continuous_scale='RdBu'
        )
        fig.update_layout(height=400)
        st.plotly_chart(fig, use_container_width=True)
else:
    st.info("Correlation data temporarily unavailable")
