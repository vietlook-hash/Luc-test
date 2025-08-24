import streamlit as st
import pandas as pd
import numpy as np
import plotly.graph_objects as go
import plotly.express as px
from datetime import datetime, timedelta
import random

# Page configuration
st.set_page_config(
    page_title="AI Wealth System - Command Center",
    page_icon="🧭",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS
st.markdown("""
<style>
.metric-card {
    background-color: #f0f2f6;
    padding: 1rem;
    border-radius: 0.5rem;
    border-left: 4px solid #00ff88;
}
.risk-alert {
    background-color: #fff3cd;
    padding: 1rem;
    border-radius: 0.5rem;
    border-left: 4px solid #ffc107;
}
.system-health {
    background-color: #d1ecf1;
    padding: 1rem;
    border-radius: 0.5rem;
    border-left: 4px solid #0dcaf0;
}
.nav-section {
    background-color: #e9ecef;
    padding: 0.5rem;
    border-radius: 0.3rem;
    margin: 0.2rem 0;
}
</style>
""", unsafe_allow_html=True)

# Sample data generators
@st.cache_data
def generate_portfolio_data():
    """Generate real-time portfolio data"""
    return {
        'nav_today': 1250000,
        'nav_change': 12750,
        'nav_change_pct': 1.03,
        'mtd_return': 5.2,
        'ytd_return': 18.7,
        'max_dd_current': -2.8,
        'var_95': 25000,
        'cvar_95': 38000,
        'var_99': 45000,
        'cvar_99': 67000
    }

@st.cache_data
def generate_positions():
    """Generate current positions"""
    return pd.DataFrame([
        {'Symbol': 'VN30F1', 'Quantity': 45, 'Avg Price': 1245.50, 'Current': 1250.00, 'P&L': 202.50, 'Weight': 35.2, 'Beta': 1.0},
        {'Symbol': 'VIC', 'Quantity': 1000, 'Avg Price': 82.50, 'Current': 84.20, 'P&L': 1700.00, 'Weight': 22.1, 'Beta': 1.15},
        {'Symbol': 'VCB', 'Quantity': 500, 'Avg Price': 78.30, 'Current': 79.10, 'P&L': 400.00, 'Weight': 18.3, 'Beta': 0.95},
        {'Symbol': 'TCB', 'Quantity': 800, 'Avg Price': 45.20, 'Current': 44.80, 'P&L': -320.00, 'Weight': 15.4, 'Beta': 1.08},
        {'Symbol': 'Cash', 'Quantity': 1, 'Avg Price': 230000, 'Current': 230000, 'P&L': 0, 'Weight': 9.0, 'Beta': 0.0}
    ])

@st.cache_data
def generate_strategy_performance():
    """Generate AI strategy performance"""
    return {
        'LSTM': {'pnl': 15750, 'sharpe': 1.67, 'win_rate': 0.68, 'max_dd': -4.2, 'trades': 89},
        'RL-Agent': {'pnl': 22340, 'sharpe': 1.89, 'win_rate': 0.71, 'max_dd': -6.1, 'trades': 156},
        'Anomaly': {'pnl': 8920, 'sharpe': 2.34, 'win_rate': 0.89, 'max_dd': -2.1, 'trades': 34},
        'Mean-Rev': {'pnl': 12680, 'sharpe': 1.45, 'win_rate': 0.73, 'max_dd': -3.8, 'trades': 67}
    }

# Navigation
st.sidebar.title("🧭 AI Wealth System v2")
st.sidebar.markdown("**Command Center**")
st.sidebar.markdown("---")

page = st.sidebar.selectbox(
    "📍 Điều hướng:",
    [
        "🧭 Command Center", 
        "📊 Portfolio & Attribution", 
        "⚠️ Risk & Guardrails",
        "⚡ Execution & TCA", 
        "💧 Liquidity & Funding",
        "🧭 Regime & Events",
        "🤖 Strategy Ops",
        "🧪 Backtest & Stress",
        "🗄️ Data & Quality",
        "📜 Compliance & Audit",
        "🧩 Automation (Royal Legend)",
        "👥 Collaboration",
        "📱 Mobile UX",
        "🎯 KPIs & OKRs"
    ]
)

# Quick Actions
st.sidebar.markdown("---")
st.sidebar.markdown("**⚡ Quick Actions (⌘K)**")
if st.sidebar.button("🔴 Kill Switch"):
    st.sidebar.error("🛑 Emergency stop activated!")
if st.sidebar.button("📊 Quick Trade"):
    st.sidebar.info("🎯 Trade interface opened")
if st.sidebar.button("⚠️ Risk Check"):
    st.sidebar.success("✅ All systems normal")

# Main pages
if page == "🧭 Command Center":
    st.title("🧭 Command Center (Real-time)")
    st.markdown("**AI Wealth System Dashboard v2 - Live Trading & Business Operations**")
    
    # Real-time metrics
    portfolio_data = generate_portfolio_data()
    
    # NAV & P&L Section
    st.subheader("💰 NAV & P&L Performance")
    col1, col2, col3, col4, col5 = st.columns(5)
    
    with col1:
        st.metric(
            "NAV T-day",
            f"${portfolio_data['nav_today']:,.0f}",
            f"{portfolio_data['nav_change_pct']:+.2f}%"
        )
    
    with col2:
        st.metric(
            "P&L Today", 
            f"${portfolio_data['nav_change']:,.0f}",
            "vs yesterday"
        )
    
    with col3:
        st.metric(
            "MTD Return",
            f"{portfolio_data['mtd_return']:+.1f}%",
            "month-to-date"
        )
    
    with col4:
        st.metric(
            "YTD Return", 
            f"{portfolio_data['ytd_return']:+.1f}%",
            "year-to-date"
        )
    
    with col5:
        st.metric(
            "Max DD Current",
            f"{portfolio_data['max_dd_current']:.1f}%",
            "from peak"
        )
    
    # VaR/CVaR Section
    st.subheader("⚠️ Risk Metrics (VaR/CVaR)")
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.metric("VaR 95%", f"${portfolio_data['var_95']:,.0f}")
    with col2:
        st.metric("CVaR 95%", f"${portfolio_data['cvar_95']:,.0f}")
    with col3:
        st.metric("VaR 99%", f"${portfolio_data['var_99']:,.0f}")
    with col4:
        st.metric("CVaR 99%", f"${portfolio_data['cvar_99']:,.0f}")
    
    # System Health
    st.markdown("---")
    st.subheader("🖥️ System Health Monitor")
    
    col1, col2, col3, col4 = st.columns(4)
    with col1:
        st.markdown("""
        <div class="system-health">
            <h4>⚡ Model Uptime</h4>
            <h2 style="color: #0dcaf0;">99.7%</h2>
            <p>All AI models operational</p>
        </div>
        """, unsafe_allow_html=True)
    
    with col2:
        st.markdown("""
        <div class="system-health">
            <h4>📡 Latency</h4>
            <h2 style="color: #0dcaf0;">12ms</h2>
            <p>Avg execution latency</p>
        </div>
        """, unsafe_allow_html=True)
    
    with col3:
        st.markdown("""
        <div class="system-health">
            <h4>🚨 Error Rate</h4>
            <h2 style="color: #0dcaf0;">0.03%</h2>
            <p>System error rate</p>
        </div>
        """, unsafe_allow_html=True)
    
    with col4:
        st.markdown("""
        <div class="system-health">
            <h4>📋 Order Queue</h4>
            <h2 style="color: #0dcaf0;">3</h2>
            <p>Pending orders</p>
        </div>
        """, unsafe_allow_html=True)
    
    # Strategy Heatmap
    st.subheader("🔥 Strategy Performance Heatmap")
    strategy_data = generate_strategy_performance()
    
    strategies = list(strategy_data.keys())
    metrics = ['P&L', 'Sharpe', 'Win Rate', 'Max DD']
    
    heatmap_data = []
    for strategy in strategies:
        row = [
            strategy_data[strategy]['pnl'],
            strategy_data[strategy]['sharpe'],
            strategy_data[strategy]['win_rate'] * 100,
            strategy_data[strategy]['max_dd']
        ]
        heatmap_data.append(row)
    
    fig = go.Figure(data=go.Heatmap(
        z=heatmap_data,
        x=metrics,
        y=strategies,
        colorscale='RdYlGn',
        text=[[f"${heatmap_data[i][0]:,.0f}" if j==0 
               else f"{heatmap_data[i][j]:.2f}" if j in [1] 
               else f"{heatmap_data[i][j]:.1f}%" if j==2
               else f"{heatmap_data[i][j]:.1f}%" 
               for j in range(len(metrics))] for i in range(len(strategies))],
        texttemplate="%{text}",
        textfont={"size": 12}
    ))
    
    fig.update_layout(
        title="AI Strategy Performance Matrix",
        height=300
    )
    st.plotly_chart(fig, use_container_width=True)
    
    # Live Alerts
    st.subheader("🚨 Live Alerts & Notifications")
    
    alerts = [
        {"level": "success", "message": "✅ LSTM model achieved 89% win rate today"},
        {"level": "warning", "message": "⚠️ VaR approaching 80% of daily limit"},
        {"level": "info", "message": "ℹ️ Royal Legend automation saved 4.2 hours today"},
        {"level": "error", "message": "🚨 Anomaly detection triggered on VIC position"}
    ]
    
    for alert in alerts:
        if alert['level'] == 'error':
            st.error(alert['message'])
        elif alert['level'] == 'warning':
            st.warning(alert['message'])
        elif alert['level'] == 'success':
            st.success(alert['message'])
        else:
            st.info(alert['message'])

elif page == "📊 Portfolio & Attribution":
    st.title("📊 Portfolio & Attribution Analysis")
    
    # Benchmark comparison
    st.subheader("📈 Performance vs Benchmark")
    
    # Generate sample performance data
    dates = pd.date_range(start='2024-01-01', periods=100, freq='D')
    portfolio_returns = np.random.normal(0.0008, 0.02, 100)
    vn30_returns = np.random.normal(0.0005, 0.018, 100)
    
    portfolio_cum = (1 + pd.Series(portfolio_returns)).cumprod()
    vn30_cum = (1 + pd.Series(vn30_returns)).cumprod()
    
    fig = go.Figure()
    fig.add_trace(go.Scatter(x=dates, y=portfolio_cum, name='Portfolio', line=dict(color='#00ff88', width=3)))
    fig.add_trace(go.Scatter(x=dates, y=vn30_cum, name='VN30 Benchmark', line=dict(color='#ff6b6b', width=2)))
    
    fig.update_layout(title="Cumulative Performance vs VN30", height=400)
    st.plotly_chart(fig, use_container_width=True)
    
    # Current positions
    st.subheader("💼 Current Positions & Risk")
    positions = generate_positions()
    
    # Add risk metrics to positions
    st.dataframe(positions, use_container_width=True)
    
    # Sector exposure
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("🏭 Sector Exposure")
        sectors = ['Banking', 'Real Estate', 'Manufacturing', 'Futures', 'Cash']
        exposures = [33.7, 22.1, 15.4, 35.2, 9.0]
        
        fig = px.pie(values=exposures, names=sectors, title="Portfolio Sector Allocation")
        st.plotly_chart(fig, use_container_width=True)
    
    with col2:
        st.subheader("📊 Rolling Metrics")
        
        rolling_sharpe = pd.Series(np.random.normal(1.5, 0.3, 30))
        rolling_sortino = pd.Series(np.random.normal(2.1, 0.4, 30))
        
        fig = go.Figure()
        fig.add_trace(go.Scatter(y=rolling_sharpe, name='30D Rolling Sharpe', line=dict(color='#00ff88')))
        fig.add_trace(go.Scatter(y=rolling_sortino, name='30D Rolling Sortino', line=dict(color='#ffa500')))
        
        fig.update_layout(title="Rolling Risk-Adjusted Returns", height=300)
        st.plotly_chart(fig, use_container_width=True)
    
    # P&L Attribution
    st.subheader("💹 P&L Attribution Analysis")
    
    attribution_data = {
        'Source': ['Asset Selection', 'Market Timing', 'Strategy Alpha', 'Costs', 'Slippage'],
        'Contribution': [8750, 3420, 12300, -1250, -890],
        'Percentage': [38.2, 14.9, 53.7, -5.5, -3.9]
    }
    
    df_attr = pd.DataFrame(attribution_data)
    
    fig = px.waterfall(
        x=df_attr['Source'], 
        y=df_attr['Contribution'],
        title="P&L Attribution Breakdown (USD)"
    )
    st.plotly_chart(fig, use_container_width=True)

elif page == "⚠️ Risk & Guardrails":
    st.title("⚠️ Risk Management & Policy-as-Code")
    
    # Risk dashboard
    portfolio_data = generate_portfolio_data()
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.subheader("📊 Value at Risk")
        
        # VaR gauge
        fig = go.Figure(go.Indicator(
            mode = "gauge+number",
            value = 2.1,
            domain = {'x': [0, 1], 'y': [0, 1]},
            title = {'text': "VaR (% of NAV)"},
            gauge = {
                'axis': {'range': [None, 5]},
                'bar': {'color': "darkblue"},
                'steps': [
                    {'range': [0, 2], 'color': "lightgray"},
                    {'range': [2, 3.5], 'color': "yellow"},
                    {'range': [3.5, 5], 'color': "red"}],
                'threshold': {
                    'line': {'color': "red", 'width': 4},
                    'thickness': 0.75,
                    'value': 3}}))
        fig.update_layout(height=250)
        st.plotly_chart(fig, use_container_width=True)
    
    with col2:
        st.subheader("🎯 Kelly Criterion")
        
        win_prob = st.slider("Win Probability", 0.0, 1.0, 0.67, 0.01)
        avg_win = st.number_input("Average Win (%)", value=2.3, step=0.1)
        avg_loss = st.number_input("Average Loss (%)", value=-1.5, step=0.1)
        
        # Kelly calculation
        if avg_loss != 0:
            win_loss_ratio = avg_win / abs(avg_loss)
            kelly_fraction = (win_prob * win_loss_ratio - (1 - win_prob)) / win_loss_ratio
            kelly_fraction = max(0, min(0.25, kelly_fraction))
        else:
            kelly_fraction = 0
        
        st.metric("Kelly Fraction", f"{kelly_fraction:.1%}")
        recommended_size = portfolio_data['nav_today'] * kelly_fraction
        st.metric("Recommended Size", f"${recommended_size:,.0f}")
    
    with col3:
        st.subheader("🚨 Circuit Breakers")
        
        breakers = [
            {"name": "Intraday DD", "threshold": "-3%", "current": "-1.2%", "status": "✅"},
            {"name": "Vol Spike", "threshold": "2x", "current": "1.3x", "status": "✅"},
            {"name": "Position Limit", "threshold": "40%", "current": "35.2%", "status": "⚠️"},
            {"name": "Leverage", "threshold": "2.0x", "current": "1.4x", "status": "✅"}
        ]
        
        for breaker in breakers:
            st.markdown(f"**{breaker['name']}** {breaker['status']}")
            st.text(f"Current: {breaker['current']} | Limit: {breaker['threshold']}")
    
    # Pre-trade checks
    st.markdown("---")
    st.subheader("🛡️ Pre-trade Checks & HITL")
    
    with st.form("pretrade_check"):
        st.markdown("**New Order Validation**")
        
        col1, col2, col3 = st.columns(3)
        with col1:
            symbol = st.selectbox("Symbol", ["VN30F1", "VIC", "VCB", "TCB"])
            side = st.selectbox("Side", ["BUY", "SELL"])
        
        with col2:
            quantity = st.number_input("Quantity", value=100, step=10)
            price = st.number_input("Price", value=1250.0, step=0.1)
        
        with col3:
            order_type = st.selectbox("Type", ["MARKET", "LIMIT", "STOP"])
            tif = st.selectbox("TIF", ["DAY", "GTC", "IOC"])
        
        if st.form_submit_button("🔍 Run Pre-trade Checks"):
            # Simulate checks
            checks = {
                "Position Size": "✅ Within limits",
                "Leverage": "✅ Below 2.0x threshold", 
                "Margin": "✅ Sufficient margin",
                "Exposure": "⚠️ Near sector limit",
                "VaR Impact": "✅ Acceptable increase"
            }
            
            for check, result in checks.items():
                if "⚠️" in result:
                    st.warning(f"{check}: {result}")
                else:
                    st.success(f"{check}: {result}")
            
            st.info("🔔 Order requires HITL approval due to sector exposure warning")
    
    # Alert settings
    st.subheader("📢 Alert Configuration")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("**Telegram/Zalo Alerts**")
        telegram_enabled = st.checkbox("📱 Telegram notifications", True)
        zalo_enabled = st.checkbox("📱 Zalo notifications", False)
        push_enabled = st.checkbox("📱 App push notifications", True)
    
    with col2:
        st.markdown("**Alert Thresholds**")
        var_threshold = st.slider("VaR threshold (%)", 1.0, 5.0, 3.0, 0.1)
        dd_threshold = st.slider("Drawdown threshold (%)", 2.0, 10.0, 5.0, 0.5)
        vol_threshold = st.slider("Volatility spike (x)", 1.5, 3.0, 2.0, 0.1)

elif page == "⚡ Execution & TCA":
    st.title("⚡ Execution Quality & Transaction Cost Analysis")
    
    # TCA Metrics
    st.subheader("📊 Transaction Cost Analysis")
    
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.metric("Implementation Shortfall", "8.2 bps", "-1.3 bps vs avg")
    
    with col2:
        st.metric("Realized Spread", "12.5 bps", "+0.8 bps vs expected")
    
    with col3:
        st.metric("Market Impact", "5.1 bps", "Normal range")
    
    with col4:
        st.metric("Timing Cost", "-2.3 bps", "Favorable")
    
    # Execution timeline
    st.subheader("⏱️ Recent Execution Timeline")
    
    executions = pd.DataFrame([
        {"Time": "09:15:23", "Symbol": "VN30F1", "Side": "BUY", "Qty": 10, "Price": 1249.5, "Slippage": "+0.8 bps", "Fill": "100%"},
        {"Time": "09:47:12", "Symbol": "VIC", "Side": "SELL", "Qty": 500, "Price": 84.1, "Slippage": "-1.2 bps", "Fill": "100%"},
        {"Time": "10:23:45", "Symbol": "VCB", "Side": "BUY", "Qty": 200, "Price": 79.0, "Slippage": "+2.1 bps", "Fill": "85%"},
        {"Time": "11:05:18", "Symbol": "TCB", "Side": "SELL", "Qty": 300, "Price": 44.7, "Slippage": "+0.5 bps", "Fill": "100%"}
    ])
    
    st.dataframe(executions, use_container_width=True)
    
    # Broker/Venue Analysis
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("🏦 Fill Quality by Broker")
        
        broker_data = {
            'Broker': ['SSI', 'VND', 'HSC', 'VPS'],
            'Fill Rate': [98.5, 96.8, 99.2, 97.1],
            'Avg Slippage': [0.8, 1.2, 0.6, 0.9]
        }
        
        fig = px.scatter(
            broker_data, 
            x='Avg Slippage', 
            y='Fill Rate',
            size=[100, 80, 120, 90],
            color='Broker',
            title="Broker Performance Matrix"
        )
        st.plotly_chart(fig, use_container_width=True)
    
    with col2:
        st.subheader("🎯 Order Type Performance")
        
        order_perf = {
            'Type': ['MARKET', 'LIMIT', 'STOP', 'ICEBERG'],
            'Success Rate': [99.8, 87.2, 92.5, 89.1],
            'Avg Cost': [12.5, 4.2, 8.9, 6.7]
        }
        
        fig = go.Figure()
        fig.add_trace(go.Bar(name='Success Rate %', x=order_perf['Type'], y=order_perf['Success Rate']))
        fig.add_trace(go.Bar(name='Avg Cost (bps)', x=order_perf['Type'], y=order_perf['Avg Cost']))
        
        fig.update_layout(title="Order Type Effectiveness", barmode='group')
        st.plotly_chart(fig, use_container_width=True)
    
    # Smart routing rules
    st.subheader("🧠 Smart Routing Configuration")
    
    with st.form("routing_rules"):
        st.markdown("**Auto-Routing Rules**")
        
        col1, col2 = st.columns(2)
        
        with col1:
            size_threshold = st.number_input("Large order threshold", value=1000, step=100)
            iceberg_enabled = st.checkbox("Enable iceberg for large orders", True)
            auto_sl = st.checkbox("Auto stop-loss", True)
        
        with col2:
            sl_distance = st.number_input("SL distance (%)", value=2.0, step=0.1)
            tp_ratio = st.number_input("TP:SL ratio", value=2.0, step=0.1)
            trailing_enabled = st.checkbox("Enable trailing stop", False)
        
        if st.form_submit_button("💾 Update Routing Rules"):
            st.success("✅ Smart routing rules updated successfully")
    
    # Audit log
    st.subheader("📋 Execution Audit Log")
    
    audit_log = pd.DataFrame([
        {"Timestamp": "2024-08-24 09:15:23", "Event": "Order Submitted", "Details": "VN30F1 BUY 10 @ MARKET", "User": "system"},
        {"Timestamp": "2024-08-24 09:15:24", "Event": "Pre-trade Check", "Details": "All validations passed", "User": "system"},
        {"Timestamp": "2024-08-24 09:15:25", "Event": "Order Routed", "Details": "Sent to SSI via FIX", "User": "system"},
        {"Timestamp": "2024-08-24 09:15:26", "Event": "Fill Received", "Details": "Filled 10 @ 1249.5", "User": "broker"}
    ])
    
    st.dataframe(audit_log, use_container_width=True)

elif page == "💧 Liquidity & Funding":
    st.title("💧 Liquidity Analysis & Funding Costs")
    
    # Order book depth proxy
    st.subheader("📊 Market Depth Analysis")
    
    # Generate order book data
    bid_prices = np.arange(1245, 1250, 0.5)
    ask_prices = np.arange(1250.5, 1255.5, 0.5)
    bid_sizes = np.random.randint(5, 50, len(bid_prices))
    ask_sizes = np.random.randint(5, 50, len(ask_prices))
    
    fig = go.Figure()
    
    fig.add_trace(go.Bar(
        x=-bid_sizes, y=bid_prices,
        orientation='h',
        name='Bids',
        marker_color='green',
        opacity=0.7
    ))
    
    fig.add_trace(go.Bar(
        x=ask_sizes, y=ask_prices,
        orientation='h', 
        name='Asks',
        marker_color='red',
        opacity=0.7
    ))
    
    fig.update_layout(
        title="Order Book Depth - VN30F1",
        xaxis_title="Volume",
        yaxis_title="Price",
        barmode='overlay',
        height=400
    )
    
    st.plotly_chart(fig, use_container_width=True)
    
    # Price impact analysis
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("💥 Price Impact Model")
        
        sizes = [100, 500, 1000, 2000, 5000]
        impacts = [0.5, 2.1, 4.8, 9.2, 18.5]
        
        fig = px.line(x=sizes, y=impacts, title="Expected Price Impact (bps)", markers=True)
        fig.update_xaxis(title="Order Size")
        fig.update_yaxis(title="Price Impact (bps)")
        st.plotly_chart(fig, use_container_width=True)
    
    with col2:
        st.subheader("📈 Basis & Roll Analysis")
        
        # Basis tracking
        dates = pd.date_range(start='2024-08-01', periods=20, freq='D')
        basis = np.random.normal(2.5, 1.2, 20)
        
        fig = px.line(x=dates, y=basis, title="F1-F2 Basis (points)", markers=True)
        fig.add_hline(y=0, line_dash="dash", line_color="red")
        st.plotly_chart(fig, use_container_width=True)
    
    # Cost breakdown
    st.subheader("💰 All-in Cost Analysis")
    
    cost_data = {
        'Component': ['Brokerage', 'Exchange Fees', 'Tax', 'Market Impact', 'Spread', 'Funding'],
        'Cost (bps)': [3.0, 1.5, 0.1, 5.2, 4.8, 2.1],
        'YTD (USD)': [12450, 6225, 415, 21580, 19920, 8715]
    }
    
    df_costs = pd.DataFrame(cost_data)
    
    col1, col2 = st.columns(2)
    
    with col1:
        fig = px.pie(df_costs, values='Cost (bps)', names='Component', title="Cost Breakdown (bps)")
        st.plotly_chart(fig, use_container_width=True)
    
    with col2:
        fig = px.bar(df_costs, x='Component', y='YTD (USD)', title="YTD Costs (USD)")
        st.plotly_chart(fig, use_container_width=True)
    
    # Margin & funding
    st.subheader("🏦 Margin & Funding Status")
    
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.metric("Margin Used", "67%", "of available")
    
    with col2:
        st.metric("Buying Power", "$890K", "remaining")
    
    with col3:
        st.metric("Borrowing Rate", "8.2%", "annual")
    
    with col4:
        st.metric("Funding Cost", "$1,240", "this month")

elif page == "🧭 Regime & Events":
    st.title("🧭 Market Regime & Event Analysis")
    
    # Regime detection
    st.subheader("🌊 Market Regime Detection")
    
    # Current regime
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.markdown("""
        <div class="metric-card">
            <h3>📈 Current Regime</h3>
            <h2 style="color: #00ff88;">TRENDING</h2>
            <p>Confidence: 84%</p>
            <p>Duration: 12 days</p>
        </div>
        """, unsafe_allow_html=True)
    
    with col2:
        st.markdown("""
        <div class="metric-card">
            <h3>📊 Volatility Regime</h3>
            <h2 style="color: #ffa500;">NORMAL</h2>
            <p>VIX equivalent: 18.2</p>
            <p>vs 30D avg: -2.1</p>
        </div>
        """, unsafe_allow_html=True)
    
    with col3:
        st.markdown("""
        <div class="metric-card">
            <h3>💹 Momentum</h3>
            <h2 style="color: #00ff88;">STRONG</h2>
            <p>Score: 7.8/10</p>
            <p>Breadth: 72%</p>
        </div>
        """, unsafe_allow_html=True)
    
    # Regime history
    st.subheader("📊 Regime History & Strategy Adaptation")
    
    dates = pd.date_range(start='2024-01-01', periods=100, freq='D')
    regimes = np.random.choice(['Trending', 'Sideways', 'Volatile'], 100, p=[0.4, 0.35, 0.25])
    regime_colors = {'Trending': 'green', 'Sideways': 'orange', 'Volatile': 'red'}
    
    fig = go.Figure()
    
    for i, regime in enumerate(['Trending', 'Sideways', 'Volatile']):
        regime_mask = np.array(regimes) == regime
        if regime_mask.any():
            fig.add_trace(go.Scatter(
                x=dates[regime_mask],
                y=np.random.normal(0, 1, regime_mask.sum()),
                mode='markers',
                name=regime,
                marker=dict(color=regime_colors[regime], size=8)
            ))
    
    fig.update_layout(title="Market Regime Classification Over Time", height=400)
    st.plotly_chart(fig, use_container_width=True)
    
    # Event calendar
    st.subheader("📅 Economic & Corporate Event Calendar")
    
    events = pd.DataFrame([
        {"Date": "2024-08-26", "Time": "09:30", "Event": "VN GDP Q2 Release", "Impact": "High", "Currency": "VND"},
        {"Date": "2024-08-27", "Time": "14:00", "Event": "VIC Earnings Call", "Impact": "Medium", "Currency": "VND"},
        {"Date": "2024-08-28", "Time": "21:30", "Event": "US Core PCE", "Impact": "High", "Currency": "USD"},
        {"Date": "2024-08-29", "Time": "10:00", "Event": "VCB Board Meeting", "Impact": "Low", "Currency": "VND"},
        {"Date": "2024-08-30", "Time": "Closed", "Event": "Independence Day", "Impact": "High", "Currency": "VND"}
    ])
    
    # Color code by impact
    def style_impact(val):
        if val == 'High':
            return 'background-color: #ffcccb'
        elif val == 'Medium': 
            return 'background-color: #ffffe0'
        else:
            return 'background-color: #90ee90'
    
    styled_events = events.style.applymap(style_impact, subset=['Impact'])
    st.dataframe(styled_events, use_container_width=True)
    
    # Event impact analysis
    st.subheader("📊 Historical Event Impact")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("**National Day Effect Analysis**")
        
        # Independence Day effect
        pre_holiday = [-0.2, 0.5, 0.8, 1.1, 0.3]
        post_holiday = [0.9, 1.2, 0.6, 0.4, 0.1]
        days = ['T-5', 'T-3', 'T-1', 'T+1', 'T+3']
        
        fig = go.Figure()
        fig.add_trace(go.Bar(x=days, y=pre_holiday + post_holiday, 
                           name='Avg Return %',
                           marker_color=['red' if x < 0 else 'green' for x in pre_holiday + post_holiday]))
        
        fig.update_layout(title="Independence Day Effect (Long Bias)", height=300)
        st.plotly_chart(fig, use_container_width=True)
    
    with col2:
        st.markdown("**Strategy Parameter Adjustment**")
        
        param_adjustments = pd.DataFrame([
            {"Regime": "Trending", "LSTM Weight": "1.2x", "RL Weight": "1.0x", "Stop Loss": "2.5%"},
            {"Regime": "Sideways", "LSTM Weight": "0.8x", "RL Weight": "1.3x", "Stop Loss": "1.8%"},
            {"Regime": "Volatile", "LSTM Weight": "0.6x", "RL Weight": "0.7x", "Stop Loss": "3.5%"}
        ])
        
        st.dataframe(param_adjustments, use_container_width=True)
    
    # Auto-adjustment rules
    st.subheader("⚙️ Auto-Adjustment Rules")
    
    with st.form("regime_rules"):
        st.markdown("**Regime-Based Parameter Rules**")
        
        col1, col2 = st.columns(2)
        
        with col1:
            trending_weight = st.slider("Trending Regime - LSTM Weight", 0.5, 2.0, 1.2, 0.1)
            sideways_weight = st.slider("Sideways Regime - RL Weight", 0.5, 2.0, 1.3, 0.1)
        
        with col2:
            volatile_stop = st.slider("Volatile Regime - Stop Loss %", 1.0, 5.0, 3.5, 0.1)
            event_bias = st.checkbox("Enable Independence Day long bias", True)
        
        if st.form_submit_button("💾 Update Auto-Adjustment Rules"):
            st.success("✅ Regime-based rules updated successfully")

elif page == "🤖 Strategy Ops":
    st.title("🤖 AI Strategy Operations & Model Management")
    
    # Strategy performance overview
    strategy_data = generate_strategy_performance()
    
    st.subheader("📊 Multi-Strategy Performance Dashboard")
    
    # Strategy cards
    cols = st.columns(4)
    
    for i, (strategy, metrics) in enumerate(strategy_data.items()):
        with cols[i]:
            st.markdown(f"""
            <div class="metric-card">
                <h4>{strategy}</h4>
                <h3 style="color: {'#00ff88' if metrics['pnl'] > 0 else '#ff6b6b'};">${metrics['pnl']:,.0f}</h3>
                <p>Sharpe: {metrics['sharpe']:.2f}</p>
                <p>Win Rate: {metrics['win_rate']:.1%}</p>
                <p>Max DD: {metrics['max_dd']:.1f}%</p>
                <p>Trades: {metrics['trades']}</p>
            </div>
            """, unsafe_allow_html=True)
    
    # Equity curves
    st.subheader("📈 Strategy Equity Curves")
    
    fig = go.Figure()
    
    for strategy, metrics in strategy_data.items():
        # Generate synthetic equity curve
        returns = np.random.normal(0.001, 0.02, 100) * (1 + metrics['sharpe']/10)
        equity_curve = (1 + pd.Series(returns)).cumprod() * 100000
        dates = pd.date_range(start='2024-01-01', periods=100, freq='D')
        
        fig.add_trace(go.Scatter(
            x=dates, 
            y=equity_curve,
            name=strategy,
            line=dict(width=2)
        ))
    
    fig.update_layout(title="Strategy Equity Curves (Normalized)", height=400)
    st.plotly_chart(fig, use_container_width=True)
    
    # Champion-Challenger framework
    st.subheader("🏆 Champion-Challenger Framework")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("**Current Champions**")
        champions = pd.DataFrame([
            {"Strategy": "RL-Agent", "Status": "Champion", "Capital": "40%", "Live Since": "2024-06-01"},
            {"Strategy": "LSTM", "Status": "Champion", "Capital": "30%", "Live Since": "2024-05-15"},
            {"Strategy": "Anomaly", "Status": "Champion", "Capital": "20%", "Live Since": "2024-07-01"},
            {"Strategy": "Mean-Rev", "Status": "Champion", "Capital": "10%", "Live Since": "2024-04-20"}
        ])
        st.dataframe(champions, use_container_width=True)
    
    with col2:
        st.markdown("**Challenger Pipeline**")
        challengers = pd.DataFrame([
            {"Model": "LSTM-v2", "Status": "Shadow", "Test Start": "2024-08-15", "Performance": "+12.3%"},
            {"Model": "Transformer", "Status": "Staging", "Test Start": "2024-08-20", "Performance": "+8.7%"},
            {"Model": "Ensemble-v3", "Status": "Testing", "Test Start": "2024-08-22", "Performance": "+15.1%"}
        ])
        st.dataframe(challengers, use_container_width=True)
    
    # Model drift monitoring
    st.subheader("📉 Model Drift & Data Shift Detection")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("**Prediction Drift Score**")
        
        dates = pd.date_range(start='2024-07-01', periods=30, freq='D')
        drift_scores = np.random.exponential(0.1, 30)
        
        fig = go.Figure()
        fig.add_trace(go.Scatter(x=dates, y=drift_scores, mode='lines+markers', name='Drift Score'))
        fig.add_hline(y=0.2, line_dash="dash", line_color="red", annotation_text="Alert Threshold")
        
        fig.update_layout(title="Model Drift Detection", height=300)
        st.plotly_chart(fig, use_container_width=True)
    
    with col2:
        st.markdown("**Feature Importance Shifts**")
        
        features = ['RSI', 'MACD', 'Volume', 'Volatility', 'Momentum']
        old_importance = [0.25, 0.20, 0.15, 0.22, 0.18]
        new_importance = [0.18, 0.25, 0.20, 0.19, 0.18]
        
        fig = go.Figure()
        fig.add_trace(go.Bar(x=features, y=old_importance, name='Previous Month', opacity=0.7))
        fig.add_trace(go.Bar(x=features, y=new_importance, name='Current Month', opacity=0.7))
        
        fig.update_layout(title="Feature Importance Evolution", height=300, barmode='group')
        st.plotly_chart(fig, use_container_width=True)
    
    # Model registry
    st.subheader("🗂️ Model Registry & Cards")
    
    models = pd.DataFrame([
        {
            "Model ID": "lstm_v1.2.3", 
            "Status": "Production", 
            "Accuracy": "67.8%", 
            "Latency": "45ms", 
            "Last Updated": "2024-08-20",
            "Owner": "AI Team"
        },
        {
            "Model ID": "rl_agent_v2.1.0", 
            "Status": "Production", 
            "Accuracy": "71.2%", 
            "Latency": "32ms", 
            "Last Updated": "2024-08-18",
            "Owner": "Quant Team"
        },
        {
            "Model ID": "anomaly_v1.5.2", 
            "Status": "Production", 
            "Accuracy": "89.1%", 
            "Latency": "28ms", 
            "Last Updated": "2024-08-22",
            "Owner": "Risk Team"
        },
        {
            "Model ID": "transformer_v1.0.0", 
            "Status": "Staging", 
            "Accuracy": "73.5%", 
            "Latency": "67ms", 
            "Last Updated": "2024-08-23",
            "Owner": "Research Team"
        }
    ])
    
    st.dataframe(models, use_container_width=True)
    
    # Explainability
    st.subheader("🔍 Model Explainability")
    
    with st.expander("View Latest LSTM Signals"):
        st.markdown("**Recent Signal Generation**")
        
        signal_data = pd.DataFrame([
            {"Time": "14:23:45", "Signal": "BUY", "Confidence": "0.78", "Key Features": "RSI oversold, volume spike"},
            {"Time": "14:45:12", "Signal": "HOLD", "Confidence": "0.45", "Key Features": "Mixed momentum signals"},
            {"Time": "15:02:33", "Signal": "SELL", "Confidence": "0.82", "Key Features": "Resistance break failure, high vol"}
        ])
        
        st.dataframe(signal_data, use_container_width=True)

elif page == "🧪 Backtest & Stress":
    st.title("🧪 Backtesting & Stress Testing Framework")
    
    # Walk-forward analysis
    st.subheader("🚶 Walk-Forward Analysis")
    
    wf_results = pd.DataFrame([
        {"Period": "2024-Q1", "Training": "2023-Q3,Q4", "CAGR": "18.7%", "Sharpe": "1.67", "Max DD": "-4.2%"},
        {"Period": "2024-Q2", "Training": "2023-Q4,2024-Q1", "CAGR": "22.3%", "Sharpe": "1.89", "Max DD": "-3.8%"},
        {"Period": "2024-Q3", "Training": "2024-Q1,Q2", "CAGR": "15.9%", "Sharpe": "1.45", "Max DD": "-5.1%"}
    ])
    
    st.dataframe(wf_results, use_container_width=True)
    
    # Monte Carlo results
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("🎲 Monte Carlo Re-sampling")
        
        # Generate Monte Carlo distribution
        mc_returns = np.random.normal(0.15, 0.12, 1000)  # 1000 simulations
        
        fig = px.histogram(mc_returns, nbins=50, title="Annual Return Distribution (1000 Simulations)")
        fig.add_vline(x=np.percentile(mc_returns, 5), line_dash="dash", line_color="red", 
                     annotation_text="5th Percentile")
        fig.add_vline(x=np.percentile(mc_returns, 95), line_dash="dash", line_color="green",
                     annotation_text="95th Percentile")
        
        st.plotly_chart(fig, use_container_width=True)
    
    with col2:
        st.subheader("📊 Monte Carlo Statistics")
        
        mc_stats = {
            "Mean Annual Return": f"{np.mean(mc_returns):.1%}",
            "Std Deviation": f"{np.std(mc_returns):.1%}",
            "5th Percentile": f"{np.percentile(mc_returns, 5):.1%}",
            "95th Percentile": f"{np.percentile(mc_returns, 95):.1%}",
            "Probability of Loss": f"{(mc_returns < 0).mean():.1%}",
            "Value at Risk (95%)": f"{np.percentile(mc_returns, 5):.1%}"
        }
        
        for stat, value in mc_stats.items():
            st.metric(stat, value)
    
    # Stress testing scenarios
    st.subheader("💥 Stress Testing Scenarios")
    
    scenarios = pd.DataFrame([
        {"Scenario": "Market Crash (-20%)", "Portfolio Impact": "-18.2%", "Recovery Time": "127 days", "Status": "✅ Survived"},
        {"Scenario": "Vol Spike (2x)", "Portfolio Impact": "-8.4%", "Recovery Time": "34 days", "Status": "✅ Survived"},
        {"Scenario": "Gap Down (-5%)", "Portfolio Impact": "-4.1%", "Recovery Time": "12 days", "Status": "✅ Survived"},
        {"Scenario": "Liquidity Crisis", "Portfolio Impact": "-12.6%", "Recovery Time": "67 days", "Status": "⚠️ Stressed"},
        {"Scenario": "Rate Spike (+200bps)", "Portfolio Impact": "-6.8%", "Recovery Time": "23 days", "Status": "✅ Survived"}
    ])
    
    st.dataframe(scenarios, use_container_width=True)
    
    # What-if analysis
    st.subheader("🔮 What-if Analysis Tool")
    
    with st.form("whatif_analysis"):
        st.markdown("**Strategy Parameter Adjustment**")
        
        col1, col2, col3 = st.columns(3)
        
        with col1:
            kelly_adj = st.slider("Kelly Multiplier", 0.5, 2.0, 1.0, 0.1)
            sl_adj = st.slider("Stop Loss %", 1.0, 5.0, 2.0, 0.1)
        
        with col2:
            tp_adj = st.slider("Take Profit %", 2.0, 10.0, 4.0, 0.1)
            rebal_freq = st.selectbox("Rebalance Frequency", ["Daily", "Weekly", "Monthly"])
        
        with col3:
            vol_target = st.slider("Vol Target %", 10, 30, 20, 1)
            max_position = st.slider("Max Position %", 20, 50, 35, 1)
        
        if st.form_submit_button("🔍 Run What-if Analysis"):
            # Simulate impact
            base_return = 18.7
            base_sharpe = 1.67
            base_dd = -4.2
            
            # Apply adjustments (simplified)
            adj_return = base_return * kelly_adj * (1 - sl_adj/100)
            adj_sharpe = base_sharpe * (0.8 + kelly_adj/5)
            adj_dd = base_dd * (0.7 + sl_adj/10)
            
            col1, col2, col3 = st.columns(3)
            
            with col1:
                st.metric("Expected Return", f"{adj_return:.1f}%", f"{adj_return-base_return:+.1f}%")
            
            with col2:
                st.metric("Expected Sharpe", f"{adj_sharpe:.2f}", f"{adj_sharpe-base_sharpe:+.2f}")
            
            with col3:
                st.metric("Expected Max DD", f"{adj_dd:.1f}%", f"{adj_dd-base_dd:+.1f}%")
    
    # Scenario library
    st.subheader("📚 Scenario Library")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("**Historical Scenarios**")
        historical = [
            "2008 Financial Crisis",
            "2020 COVID Crash", 
            "2018 Trade War",
            "2015 China Devaluation",
            "2022 Russia Invasion"
        ]
        
        selected_historical = st.selectbox("Select Historical Scenario", historical)
        
        if st.button("📊 Run Historical Replay"):
            st.info(f"Running {selected_historical} scenario replay...")
    
    with col2:
        st.markdown("**Custom Scenarios**")
        
        with st.form("custom_scenario"):
            market_shock = st.slider("Market Shock %", -30, -5, -15)
            vol_increase = st.slider("Vol Increase (x)", 1.5, 5.0, 2.5, 0.1)
            duration_days = st.number_input("Duration (days)", 1, 90, 30)
            
            if st.form_submit_button("🎯 Run Custom Scenario"):
                impact = market_shock * 0.8  # Portfolio beta assumption
                st.warning(f"Estimated portfolio impact: {impact:.1f}%")

elif page == "🗄️ Data & Quality":
    st.title("🗄️ Data Management & Quality Control")
    
    # Data freshness dashboard
    st.subheader("⏰ Data Freshness Monitor")
    
    data_sources = pd.DataFrame([
        {"Source": "VN30 Futures", "Last Update": "14:58:23", "SLA": "< 30s", "Status": "🟢 Fresh", "Records": "1,247"},
        {"Source": "Equity Prices", "Last Update": "14:58:20", "SLA": "< 30s", "Status": "🟢 Fresh", "Records": "5,890"},
        {"Source": "News Feed", "Last Update": "14:57:45", "SLA": "< 60s", "Status": "🟢 Fresh", "Records": "89"},
        {"Source": "Macro Data", "Last Update": "09:15:00", "SLA": "< 1h", "Status": "🟡 Stale", "Records": "234"},
        {"Source": "Earnings", "Last Update": "08:30:00", "SLA": "< 2h", "Status": "🟠 Warning", "Records": "45"}
    ])
    
    st.dataframe(data_sources, use_container_width=True)
    
    # Data quality metrics
    st.subheader("🔍 Data Quality Metrics")
    
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.metric("Completeness", "98.7%", "+0.3%")
    
    with col2:
        st.metric("Accuracy", "99.2%", "+0.1%")
    
    with col3:
        st.metric("Timeliness", "96.8%", "-1.2%")
    
    with col4:
        st.metric("Consistency", "97.9%", "+0.4%")
    
    # Missing data detection
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("🕳️ Missing Data Detection")
        
        missing_data = {
            'Field': ['Price', 'Volume', 'Bid/Ask', 'News Sentiment', 'Macro Indicators'],
            'Missing %': [0.1, 0.3, 1.2, 4.5, 2.8],
            'Action': ['Auto-fill', 'Auto-fill', 'Skip', 'Alert', 'Manual']
        }
        
        df_missing = pd.DataFrame(missing_data)
        st.dataframe(df_missing, use_container_width=True)
    
    with col2:
        st.subheader("📊 Outlier Detection")
        
        # Generate outlier detection plot
        data = np.random.normal(100, 15, 100)
        outliers = np.random.normal(100, 50, 5)
        all_data = np.concatenate([data, outliers])
        
        fig = px.box(y=all_data, title="Price Data Outlier Detection")
        st.plotly_chart(fig, use_container_width=True)
    
    # Schema contracts
    st.subheader("📋 Schema Contracts & Validation")
    
    schemas = pd.DataFrame([
        {"Table": "prices", "Schema Version": "v1.2.3", "Last Change": "2024-08-15", "Validation": "✅ Pass"},
        {"Table": "trades", "Schema Version": "v2.1.0", "Last Change": "2024-08-10", "Validation": "✅ Pass"},
        {"Table": "news", "Schema Version": "v1.5.1", "Last Change": "2024-08-20", "Validation": "⚠️ Warning"},
        {"Table": "signals", "Schema Version": "v3.0.0", "Last Change": "2024-08-22", "Validation": "✅ Pass"}
    ])
    
    st.dataframe(schemas, use_container_width=True)
    
    # Data lineage
    st.subheader("🔗 Data Lineage Tracking")
    
    with st.expander("View Data Flow: Price → Signal → Order"):
        st.markdown("""
        **Data Lineage Flow:**
        
        1. **Raw Price Data** (SSI API) → **Cleaned Prices** (data_processor)
        2. **Cleaned Prices** + **Technical Indicators** → **Feature Store** (feature_engine)
        3. **Feature Store** → **LSTM Model** → **Trading Signals** (ai_models)
        4. **Trading Signals** + **Risk Checks** → **Orders** (execution_engine)
        5. **Orders** → **Trade Confirmations** → **Portfolio Updates** (portfolio_manager)
        """)
        
        lineage_data = pd.DataFrame([
            {"Step": "1", "Component": "data_processor", "Input": "raw_prices_ssi", "Output": "cleaned_prices", "Timestamp": "14:58:23"},
            {"Step": "2", "Component": "feature_engine", "Input": "cleaned_prices", "Output": "features_store", "Timestamp": "14:58:24"},
            {"Step": "3", "Component": "lstm_model", "Input": "features_store", "Output": "signals", "Timestamp": "14:58:25"},
            {"Step": "4", "Component": "risk_engine", "Input": "signals", "Output": "validated_signals", "Timestamp": "14:58:26"},
            {"Step": "5", "Component": "execution_engine", "Input": "validated_signals", "Output": "orders", "Timestamp": "14:58:27"}
        ])
        
        st.dataframe(lineage_data, use_container_width=True)
    
    # Time travel capability
    st.subheader("⏰ Time Travel & Data Recovery")
    
    with st.form("time_travel"):
        st.markdown("**Point-in-Time Data Recovery**")
        
        col1, col2 = st.columns(2)
        
        with col1:
            recovery_date = st.date_input("Recovery Date", value=datetime.now().date())
            recovery_time = st.time_input("Recovery Time", value=datetime.now().time())
        
        with col2:
            data_table = st.selectbox("Data Table", ["prices", "trades", "signals", "portfolio"])
            recovery_scope = st.selectbox("Scope", ["Full Table", "Specific Symbol", "Date Range"])
        
        if st.form_submit_button("🔄 Initiate Time Travel Recovery"):
            st.success(f"✅ Time travel initiated for {data_table} at {recovery_date} {recovery_time}")
            st.info("Recovery job #TT-20240824-001 started. ETA: 15 minutes")
    
    # Data quality alerts
    st.subheader("🚨 Data Quality Alerts")
    
    quality_alerts = [
        {"severity": "warning", "message": "⚠️ News sentiment data missing for 4.5% of records"},
        {"severity": "info", "message": "ℹ️ Macro data refresh completed successfully"},
        {"severity": "success", "message": "✅ All price feeds operating within SLA"}
    ]
    
    for alert in quality_alerts:
        if alert['severity'] == 'warning':
            st.warning(alert['message'])
        elif alert['severity'] == 'success':
            st.success(alert['message'])
        else:
            st.info(alert['message'])

elif page == "📜 Compliance & Audit":
    st.title("📜 Compliance, Audit & Risk Controls")
    
    # Access control
    st.subheader("🔐 Role-Based Access Control (RBAC)")
    
    users = pd.DataFrame([
        {"User": "le.duc.luc", "Role": "Portfolio Manager", "Permissions": "Full Trading", "Last Login": "14:45:23", "Status": "🟢 Active"},
        {"User": "ai.system", "Role": "System", "Permissions": "Auto Trading", "Last Login": "14:58:27", "Status": "🟢 Active"},
        {"User": "risk.officer", "Role": "Risk Manager", "Permissions": "Read + Kill Switch", "Last Login": "09:15:12", "Status": "🟢 Active"},
        {"User": "auditor.external", "Role": "Auditor", "Permissions": "Read Only", "Last Login": "2024-08-20", "Status": "🟡 Inactive"}
    ])
    
    st.dataframe(users, use_container_width=True)
    
    # Decision log
    st.subheader("📝 Decision Log & Evidence Trail")
    
    decisions = pd.DataFrame([
        {
            "Timestamp": "14:45:23", 
            "Decision": "BUY VN30F1 x10", 
            "User": "ai.system", 
            "Reason": "LSTM strong signal", 
            "Evidence": "📸 Screenshot", 
            "Approved By": "Auto"
        },
        {
            "Timestamp": "14:23:15", 
            "Decision": "Increase Kelly to 1.2x", 
            "User": "le.duc.luc", 
            "Reason": "High conviction setup", 
            "Evidence": "📊 Analysis", 
            "Approved By": "Self"
        },
        {
            "Timestamp": "13:58:45", 
            "Decision": "Kill all positions", 
            "User": "risk.officer", 
            "Reason": "VaR breach", 
            "Evidence": "🚨 Alert log", 
            "Approved By": "Risk Policy"
        }
    ])
    
    st.dataframe(decisions, use_container_width=True)
    
    # Change management
    st.subheader("🔄 Change Management & Approval")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("**Pending Approvals**")
        
        pending = pd.DataFrame([
            {"Change": "Update LSTM model v1.2.4", "Requestor": "AI Team", "Risk Level": "Medium", "Status": "⏳ Pending"},
            {"Change": "Increase position limit to 45%", "Requestor": "Portfolio", "Risk Level": "High", "Status": "⏳ Pending"},
            {"Change": "Add new data source", "Requestor": "Data Team", "Risk Level": "Low", "Status": "✅ Approved"}
        ])
        
        st.dataframe(pending, use_container_width=True)
    
    with col2:
        st.markdown("**Approval Workflow**")
        
        workflow_steps = [
            "1. Change Request Submitted",
            "2. Risk Assessment",
            "3. Technical Review", 
            "4. Risk Officer Approval",
            "5. Portfolio Manager Sign-off",
            "6. Implementation",
            "7. Post-Change Monitoring"
        ]
        
        for i, step in enumerate(workflow_steps):
            if i < 4:
                st.success(f"✅ {step}")
            elif i == 4:
                st.warning(f"⏳ {step}")
            else:
                st.info(f"⏸️ {step}")
    
    # Audit trail
    st.subheader("🔍 Audit Trail & Compliance Log")
    
    audit_events = pd.DataFrame([
        {"Time": "14:58:27", "Event": "Order Execution", "Details": "VN30F1 BUY 10 @ 1249.5", "Hash": "a1b2c3d4"},
        {"Time": "14:45:23", "Event": "Model Decision", "Details": "LSTM signal confidence 0.78", "Hash": "e5f6g7h8"},
        {"Time": "14:30:15", "Event": "Risk Check", "Details": "VaR validation passed", "Hash": "i9j0k1l2"},
        {"Time": "14:15:12", "Event": "Parameter Change", "Details": "Kelly multiplier 1.0 → 1.2", "Hash": "m3n4o5p6"}
    ])
    
    st.dataframe(audit_events, use_container_width=True)
    
    # Compliance metrics
    st.subheader("📊 Compliance Metrics")
    
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.metric("Policy Violations", "0", "this month")
    
    with col2:
        st.metric("Failed Logins", "3", "this week")
    
    with col3:
        st.metric("Unauthorized Access", "0", "this month")
    
    with col4:
        st.metric("Audit Score", "98.5%", "last review")
    
    # Evidence bundles
    st.subheader("📦 Evidence Bundles")
    
    with st.expander("View Evidence Bundle: Trade #20240824-001"):
        st.markdown("**Trade Evidence Package**")
        
        col1, col2 = st.columns(2)
        
        with col1:
            st.markdown("""
            **Trade Details:**
            - Symbol: VN30F1
            - Side: BUY
            - Quantity: 10
            - Price: 1249.5
            - Timestamp: 14:45:23
            """)
            
            st.markdown("""
            **Market Context:**
            - VN30 Price: 1248.2
            - Volume: 1.2M
            - Volatility: 18.2%
            - Momentum: Strong
            """)
        
        with col2:
            st.markdown("""
            **Decision Rationale:**
            - LSTM Signal: BUY (0.78 confidence)
            - Risk Check: Passed
            - Kelly Fraction: 12.5%
            - Pre-trade VaR: 2.1%
            """)
            
            st.markdown("""
            **Attachments:**
            - 📸 Screenshot at decision time
            - 📊 Model output log
            - 📋 Risk assessment report
            - 🔗 Market data snapshot
            """)
    
    # Regulatory reporting
    st.subheader("📋 Regulatory Reporting")
    
    reports = pd.DataFrame([
        {"Report": "Daily Position Report", "Due": "Daily 18:00", "Last Submitted": "17:58:45", "Status": "✅ Submitted"},
        {"Report": "Weekly Risk Report", "Due": "Friday 17:00", "Last Submitted": "2024-08-23", "Status": "✅ Submitted"},
        {"Report": "Monthly P&L Report", "Due": "Monthly 15th", "Last Submitted": "2024-08-15", "Status": "✅ Submitted"},
        {"Report": "Quarterly Compliance", "Due": "Quarterly End", "Last Submitted": "2024-07-31", "Status": "✅ Submitted"}
    ])
    
    st.dataframe(reports, use_container_width=True)

elif page == "🧩 Automation (Royal Legend)":
    st.title("🧩 Royal Legend JSC - Business Automation Hub")
    
    # Automation overview
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.metric("Active Workflows", "12", "+2 this month")
    
    with col2:
        st.metric("Success Rate", "94.7%", "+1.2%")
    
    with col3:
        st.metric("Time Saved", "187 hrs", "this month")
    
    with col4:
        st.metric("ROI", "340%", "annualized")
    
    # Workflow status
    st.subheader("🔧 Workflow Status Dashboard")
    
    workflows = pd.DataFrame([
        {"Workflow": "Lead Generation", "Department": "Sales", "Status": "🟢 Active", "Success Rate": "96%", "Last Run": "2 hrs ago", "Output": "47 leads"},
        {"Workflow": "Customer Onboarding", "Department": "CRM", "Status": "🟢 Active", "Success Rate": "98%", "Last Run": "15 min ago", "Output": "23 customers"},
        {"Workflow": "Invoice Processing", "Department": "Finance", "Status": "🟢 Active", "Success Rate": "92%", "Last Run": "1 hr ago", "Output": "89 invoices"},
        {"Workflow": "Quality Control", "Department": "Operations", "Status": "🟡 Warning", "Success Rate": "87%", "Last Run": "4 hrs ago", "Output": "34 reports"},
        {"Workflow": "Inventory Management", "Department": "Warehouse", "Status": "🟢 Active", "Success Rate": "95%", "Last Run": "30 min ago", "Output": "1,247 updates"},
        {"Workflow": "Email Campaigns", "Department": "Marketing", "Status": "🟢 Active", "Success Rate": "89%", "Last Run": "3 hrs ago", "Output": "567 emails"},
        {"Workflow": "Document Processing", "Department": "Legal", "Status": "🟠 Error", "Success Rate": "78%", "Last Run": "6 hrs ago", "Output": "12 docs"},
        {"Workflow": "Price Updates", "Department": "Sales", "Status": "🟢 Active", "Success Rate": "99%", "Last Run": "5 min ago", "Output": "234 updates"},
        {"Workflow": "Shipment Tracking", "Department": "Logistics", "Status": "🟢 Active", "Success Rate": "97%", "Last Run": "45 min ago", "Output": "156 updates"},
        {"Workflow": "Customer Support", "Department": "Service", "Status": "🟡 Warning", "Success Rate": "82%", "Last Run": "2 hrs ago", "Output": "67 tickets"},
        {"Workflow": "Social Media", "Department": "Marketing", "Status": "🟢 Active", "Success Rate": "91%", "Last Run": "1 hr ago", "Output": "23 posts"},
        {"Workflow": "Data Backup", "Department": "IT", "Status": "🟢 Active", "Success Rate": "100%", "Last Run": "12 hrs ago", "Output": "All systems"}
    ])
    
    st.dataframe(workflows, use_container_width=True)
    
    # AI Model Performance
    st.subheader("🤖 AI Model Performance")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("**Model Accuracy Tracking**")
        
        models = pd.DataFrame([
            {"Model": "Document Classification", "Accuracy": "94.2%", "Latency": "45ms", "Status": "🟢 Production"},
            {"Model": "Quality Prediction", "Accuracy": "96.8%", "Latency": "67ms", "Status": "🟢 Production"},
            {"Model": "Demand Forecasting", "Accuracy": "87.3%", "Latency": "123ms", "Status": "🟢 Production"},
            {"Model": "Price Optimization", "Accuracy": "89.7%", "Latency": "89ms", "Status": "🟡 Testing"},
            {"Model": "Customer Segmentation", "Accuracy": "92.1%", "Latency": "234ms", "Status": "🟢 Production"}
        ])
        
        st.dataframe(models, use_container_width=True)
    
    with col2:
        st.markdown("**Error Handling & Handover**")
        
        # Auto handover when errors
        handovers = pd.DataFrame([
            {"Time": "13:45:23", "Workflow": "Document Processing", "Error": "OCR failed", "Handover": "→ Human operator", "Status": "🔄 In progress"},
            {"Time": "11:23:15", "Workflow": "Customer Support", "Error": "Complex query", "Handover": "→ Senior agent", "Status": "✅ Resolved"},
            {"Time": "09:15:44", "Workflow": "Quality Control", "Error": "Anomaly detected", "Handover": "→ QC supervisor", "Status": "✅ Resolved"}
        ])
        
        st.dataframe(handovers, use_container_width=True)
    
    # ROI Analysis
    st.subheader("💰 ROI & Business Impact Analysis")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("**Cost Savings Breakdown**")
        
        savings_data = {
            'Category': ['Labor Cost', 'Error Reduction', 'Time Savings', 'Process Efficiency'],
            'Monthly Savings': [15240, 4670, 8920, 12450],
            'Implementation Cost': [8000, 3000, 4500, 6000]
        }
        
        df_savings = pd.DataFrame(savings_data)
        
        fig = px.bar(df_savings, x='Category', y=['Monthly Savings', 'Implementation Cost'], 
                    title="Cost-Benefit Analysis", barmode='group')
        st.plotly_chart(fig, use_container_width=True)
    
    with col2:
        st.markdown("**Productivity Metrics**")
        
        productivity = {
            'Metric': ['Orders Processed', 'Lead Response Time', 'Invoice Accuracy', 'Customer Satisfaction'],
            'Before Automation': [450, 180, 92, 4.2],
            'After Automation': [1247, 45, 98, 4.7]
        }
        
        df_prod = pd.DataFrame(productivity)
        
        fig = go.Figure()
        fig.add_trace(go.Bar(name='Before', x=df_prod['Metric'], y=df_prod['Before Automation']))
        fig.add_trace(go.Bar(name='After', x=df_prod['Metric'], y=df_prod['After Automation']))
        
        fig.update_layout(title="Productivity Improvement", barmode='group')
        st.plotly_chart(fig, use_container_width=True)
    
    # Cashew export specific automation
    st.subheader("🥥 Cashew Export Operations")
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.metric("Export Orders", "1,456", "+12% MTD")
        st.metric("Quality Score", "98.2%", "+0.5%")
    
    with col2:
        st.metric("On-time Delivery", "96.7%", "+2.1%")
        st.metric("Customer Complaints", "3", "-67%")
    
    with col3:
        st.metric("Processing Time", "4.2 hrs", "-2.8 hrs")
        st.metric("Cost per Order", "$23.45", "-$5.20")
    
    # Export process automation
    export_processes = pd.DataFrame([
        {"Process": "Order Intake", "Automation Level": "100%", "Time Saved": "75%", "Error Reduction": "90%"},
        {"Process": "Quality Inspection", "Automation Level": "85%", "Time Saved": "60%", "Error Reduction": "85%"},
        {"Process": "Documentation", "Automation Level": "95%", "Time Saved": "80%", "Error Reduction": "95%"},
        {"Process": "Shipping Coordination", "Automation Level": "90%", "Time Saved": "70%", "Error Reduction": "88%"},
        {"Process": "Customer Communication", "Automation Level": "80%", "Time Saved": "65%", "Error Reduction": "82%"}
    ])
    
    st.dataframe(export_processes, use_container_width=True)
    
    # Workflow designer
    st.subheader("⚙️ Workflow Designer")
    
    with st.expander("Create New Automation Workflow"):
        with st.form("new_workflow"):
            workflow_name = st.text_input("Workflow Name", placeholder="e.g., Customer Follow-up Automation")
            department = st.selectbox("Department", ["Sales", "Marketing", "Operations", "Finance", "Legal", "IT"])
            
            trigger = st.selectbox("Trigger", [
                "New Customer Registration",
                "Order Received", 
                "Payment Confirmed",
                "Quality Check Failed",
                "Inventory Low",
                "Time-based (Schedule)"
            ])
            
            actions = st.multiselect("Actions", [
                "Send Email",
                "Update Database", 
                "Generate Report",
                "Create Task",
                "Send Notification",
                "Run AI Model",
                "Call API",
                "Generate Document"
            ])
            
            priority = st.selectbox("Priority", ["Low", "Medium", "High", "Critical"])
            
            if st.form_submit_button("🚀 Create Workflow"):
                st.success(f"✅ Workflow '{workflow_name}' created successfully!")
                st.info("Workflow will be deployed to staging environment for testing.")

elif page == "👥 Collaboration":
    st.title("👥 Team Collaboration & Communication")
    
    # Task assignment
    st.subheader("📋 Task Assignment & Management")
    
    tasks = pd.DataFrame([
        {"Task": "Review LSTM model performance", "Assigned To": "AI Team", "Priority": "High", "Due": "2024-08-25", "Status": "🔄 In Progress"},
        {"Task": "Update risk limits for Q4", "Assigned To": "Risk Officer", "Priority": "Medium", "Due": "2024-08-27", "Status": "⏳ Pending"},
        {"Task": "Optimize execution latency", "Assigned To": "Tech Team", "Priority": "High", "Due": "2024-08-26", "Status": "🔄 In Progress"},
        {"Task": "Prepare quarterly report", "Assigned To": "Portfolio Manager", "Priority": "Low", "Due": "2024-08-30", "Status": "📋 Todo"},
        {"Task": "Test new data feed", "Assigned To": "Data Team", "Priority": "Medium", "Due": "2024-08-28", "Status": "✅ Completed"}
    ])
    
    st.dataframe(tasks, use_container_width=True)
    
    # Comments on trades/strategies
    st.subheader("💬 Trade & Strategy Comments")
    
    with st.expander("Comments on Trade #20240824-001 (VN30F1 BUY)"):
        comments = [
            {
                "user": "le.duc.luc",
                "time": "14:45:23", 
                "comment": "Good entry on LSTM signal, watching for momentum continuation",
                "type": "analysis"
            },
            {
                "user": "risk.officer",
                "time": "14:47:12",
                "comment": "Position size within limits, VaR impact acceptable",
                "type": "risk"
            },
            {
                "user": "ai.system",
                "time": "15:02:45",
                "comment": "Trade +0.8% unrealized, trailing stop updated to breakeven",
                "type": "system"
            }
        ]
        
        for comment in comments:
            with st.container():
                col1, col2 = st.columns([1, 4])
                with col1:
                    st.markdown(f"**{comment['user']}**")
                    st.markdown(f"*{comment['time']}*")
                with col2:
                    if comment['type'] == 'risk':
                        st.warning(comment['comment'])
                    elif comment['type'] == 'system':
                        st.info(comment['comment'])
                    else:
                        st.markdown(comment['comment'])
        
        # Add new comment
        with st.form("add_comment"):
            new_comment = st.text_area("Add Comment", placeholder="Share your analysis or observation...")
            comment_type = st.selectbox("Comment Type", ["Analysis", "Risk", "Technical", "General"])
            
            if st.form_submit_button("💬 Add Comment"):
                st.success("✅ Comment added successfully!")
    
    # Post-mortem templates
    st.subheader("📊 Post-Mortem Analysis")
    
    with st.expander("Post-Mortem: Strategy Underperformance (2024-08-20)"):
        st.markdown("""
        **Incident Summary:**
        - Date: 2024-08-20
        - Issue: LSTM strategy underperformed by -2.3% vs expected
        - Duration: Full trading session
        - Impact: Portfolio drag of -0.8%
        
        **Timeline:**
        - 09:30: Strategy deployed normally
        - 10:45: First sign of underperformance noticed
        - 11:30: Manual review initiated
        - 14:00: Root cause identified
        - 15:30: Corrective actions implemented
        
        **Root Cause:**
        - Model trained on data with different volatility regime
        - Feature normalization issue with new data feed
        - Overfit to recent market conditions
        
        **Action Items:**
        1. ✅ Update model training with regime awareness
        2. ✅ Fix feature normalization pipeline  
        3. 🔄 Implement regime detection alerts
        4. 📋 Schedule monthly model review
        
        **Lessons Learned:**
        - Need better out-of-sample validation
        - Regime detection should trigger model review
        - Manual oversight crucial during volatility shifts
        """)
    
    # Team communication
    st.subheader("📢 Team Communication Hub")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("**Recent Announcements**")
        
        announcements = [
            "🎯 Q3 performance target: +15% net return",
            "⚙️ System maintenance scheduled for weekend",
            "📊 New risk metrics dashboard deployed",
            "🤖 LSTM model v1.2.4 ready for testing"
        ]
        
        for announcement in announcements:
            st.info(announcement)
    
    with col2:
        st.markdown("**Team Status**")
        
        team_status = pd.DataFrame([
            {"Team Member": "le.duc.luc", "Status": "🟢 Available", "Location": "Ho Chi Minh", "Last Active": "Now"},
            {"Team Member": "risk.officer", "Status": "🟡 Busy", "Location": "Hanoi", "Last Active": "5 min ago"},
            {"Team Member": "ai.team", "Status": "🟢 Available", "Location": "Remote", "Last Active": "2 min ago"},
            {"Team Member": "data.team", "Status": "🔴 Away", "Location": "Da Nang", "Last Active": "2 hrs ago"}
        ])
        
        st.dataframe(team_status, use_container_width=True)
    
    # Knowledge sharing
    st.subheader("📚 Knowledge Base")
    
    with st.form("knowledge_search"):
        search_query = st.text_input("Search Knowledge Base", placeholder="e.g., VaR calculation methodology")
        
        if st.form_submit_button("🔍 Search"):
            # Mock search results
            results = [
                "📄 VaR Calculation Guidelines (Risk Team)",
                "🤖 LSTM Model Documentation (AI Team)", 
                "⚡ Execution Best Practices (Trading)",
                "🧩 Royal Legend Automation Guide (Ops)"
            ]
            
            st.markdown("**Search Results:**")
            for result in results:
                st.markdown(f"- {result}")
    
    # Meeting scheduler
    st.subheader("📅 Meeting & Review Scheduler")
    
    with st.form("schedule_meeting"):
        meeting_type = st.selectbox("Meeting Type", [
            "Daily Standup",
            "Weekly Risk Review", 
            "Monthly Strategy Review",
            "Quarterly Business Review",
            "Ad-hoc Discussion"
        ])
        
        col1, col2 = st.columns(2)
        with col1:
            meeting_date = st.date_input("Date")
            attendees = st.multiselect("Attendees", [
                "le.duc.luc", "risk.officer", "ai.team", "data.team", "ops.team"
            ])
        
        with col2:
            meeting_time = st.time_input("Time")
            agenda = st.text_area("Agenda", placeholder="Meeting topics and objectives...")
        
        if st.form_submit_button("📅 Schedule Meeting"):
            st.success("✅ Meeting scheduled successfully!")
            st.info("Calendar invites sent to all attendees")

elif page == "📱 Mobile UX":
    st.title("📱 Mobile-First User Experience")
    
    # Quick trade interface
    st.subheader("⚡ Quick Trade Interface")
    
    with st.container():
        st.markdown("""
        <div style="background-color: #f0f2f6; padding: 1rem; border-radius: 0.5rem; border: 2px solid #00ff88;">
            <h4>📱 Mobile Quick Trade</h4>
            <p>Optimized for touch interface and one-handed operation</p>
        </div>
        """, unsafe_allow_html=True)
        
        col1, col2, col3 = st.columns(3)
        
        with col1:
            if st.button("🟢 BUY VN30", use_container_width=True, help="Quick buy with default size"):
                st.success("✅ Buy order queued")
        
        with col2:
            if st.button("🔴 SELL VN30", use_container_width=True, help="Quick sell with default size"):
                st.warning("⚠️ Sell order queued")
        
        with col3:
            if st.button("🛑 CLOSE ALL", use_container_width=True, help="Emergency close all positions"):
                st.error("🚨 Close all triggered")
    
    # Widget watchlist
    st.subheader("👁️ Watchlist Widget")
    
    watchlist = pd.DataFrame([
        {"Symbol": "VN30F1", "Price": "1,249.5", "Change": "+0.8%", "Alert": "🔔"},
        {"Symbol": "VIC", "Price": "84.20", "Change": "+2.1%", "Alert": ""},
        {"Symbol": "VCB", "Price": "79.10", "Change": "+1.0%", "Alert": ""},
        {"Symbol": "TCB", "Price": "44.80", "Change": "-0.9%", "Alert": "⚠️"}
    ])
    
    # Style the watchlist for mobile
    st.markdown("**📊 Live Prices**")
    
    for _, row in watchlist.iterrows():
        with st.container():
            col1, col2, col3, col4 = st.columns([2, 2, 2, 1])
            
            with col1:
                st.markdown(f"**{row['Symbol']}**")
            
            with col2:
                st.markdown(f"**{row['Price']}**")
            
            with col3:
                color = "🟢" if "+" in row['Change'] else "🔴"
                st.markdown(f"{color} **{row['Change']}**")
            
            with col4:
                if row['Alert']:
                    st.markdown(row['Alert'])
    
    # Push notifications
    st.subheader("🔔 Push Notifications")
    
    notification_settings = {
        "Price Alerts": True,
        "Trade Confirmations": True,
        "Risk Warnings": True,
        "System Updates": False,
        "Daily Summary": True,
        "Weekly Report": True
    }
    
    st.markdown("**Notification Settings**")
    
    for setting, enabled in notification_settings.items():
        col1, col2 = st.columns([3, 1])
        with col1:
            st.markdown(setting)
        with col2:
            if enabled:
                st.markdown("🟢 ON")
            else:
                st.markdown("🔴 OFF")
    
    # Biometric authentication
    st.subheader("🔐 Biometric Security")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("""
        <div style="background-color: #d1ecf1; padding: 1rem; border-radius: 0.5rem;">
            <h4>👆 Touch ID</h4>
            <p>Status: ✅ Enabled</p>
            <p>Last Used: 2 hours ago</p>
            <p>Success Rate: 98.5%</p>
        </div>
        """, unsafe_allow_html=True)
    
    with col2:
        st.markdown("""
        <div style="background-color: #d1ecf1; padding: 1rem; border-radius: 0.5rem;">
            <h4>😊 Face ID</h4>
            <p>Status: ✅ Enabled</p>
            <p>Last Used: 30 min ago</p>
            <p>Success Rate: 99.2%</p>
        </div>
        """, unsafe_allow_html=True)
    
    # Offline capabilities
    st.subheader("📴 Offline Mode")
    
    offline_features = [
        "✅ View cached portfolio data",
        "✅ Read historical reports", 
        "✅ Access emergency contacts",
        "⏳ Queue orders (execute when online)",
        "❌ Live data updates",
        "❌ Real-time trading"
    ]
    
    st.markdown("**Available in Offline Mode:**")
    for feature in offline_features:
        st.markdown(feature)
    
    # Mobile-optimized charts
    st.subheader("📊 Mobile Charts")
    
    # Simplified chart for mobile
    dates = pd.date_range(start='2024-08-01', periods=24, freq='D')
    prices = 1000 + np.cumsum(np.random.normal(0, 10, 24))
    
    fig = go.Figure()
    fig.add_trace(go.Scatter(
        x=dates, 
        y=prices,
        mode='lines',
        name='Portfolio Value',
        line=dict(color='#00ff88', width=3)
    ))
    
    fig.update_layout(
        title="Portfolio Performance (24D)",
        height=250,  # Smaller height for mobile
        showlegend=False,
        margin=dict(l=0, r=0, t=30, b=0)
    )
    
    st.plotly_chart(fig, use_container_width=True)
    
    # Quick actions menu
    st.subheader("⚡ Quick Actions Menu")
    
    quick_actions = [
        {"action": "📊 View Portfolio", "shortcut": "⌘P"},
        {"action": "⚡ Quick Trade", "shortcut": "⌘T"},
        {"action": "⚠️ Risk Check", "shortcut": "⌘R"},
        {"action": "🔔 Alerts", "shortcut": "⌘A"},
        {"action": "📱 Settings", "shortcut": "⌘S"},
        {"action": "🆘 Emergency", "shortcut": "⌘E"}
    ]
    
    cols = st.columns(3)
    
    for i, action in enumerate(quick_actions):
        with cols[i % 3]:
            if st.button(f"{action['action']}\n{action['shortcut']}", use_container_width=True):
                st.info(f"Triggered: {action['action']}")

elif page == "🎯 KPIs & OKRs":
    st.title("🎯 Key Performance Indicators & Objectives")
    
    # Performance KPIs
    st.subheader("📈 Trading Performance KPIs")
    
    kpi_data = {
        'Metric': ['CAGR', 'Sharpe Ratio', 'Sortino Ratio', 'Max Drawdown', 'Hit Rate', 'Expectancy', 'Profit Factor'],
        'Current': [18.7, 1.67, 2.14, -4.2, 68.3, 0.85, 1.94],
        'Target': [20.0, 1.50, 2.00, -5.0, 65.0, 0.80, 1.80],
        'YTD': [18.7, 1.67, 2.14, -4.2, 68.3, 0.85, 1.94],
        'Status': ['🟢', '🟢', '🟢', '🟢', '🟢', '🟢', '🟢']
    }
    
    df_kpis = pd.DataFrame(kpi_data)
    
    # Create gauge charts for key metrics
    col1, col2, col3 = st.columns(3)
    
    with col1:
        # CAGR Gauge
        fig = go.Figure(go.Indicator(
            mode = "gauge+number+delta",
            value = 18.7,
            domain = {'x': [0, 1], 'y': [0, 1]},
            title = {'text': "CAGR (%)"},
            delta = {'reference': 20.0},
            gauge = {
                'axis': {'range': [None, 30]},
                'bar': {'color': "darkblue"},
                'steps': [
                    {'range': [0, 15], 'color': "lightgray"},
                    {'range': [15, 25], 'color': "gray"}],
                'threshold': {
                    'line': {'color': "red", 'width': 4},
                    'thickness': 0.75,
                    'value': 20}}))
        fig.update_layout(height=200, margin=dict(l=0, r=0, t=30, b=0))
        st.plotly_chart(fig, use_container_width=True)
    
    with col2:
        # Sharpe Ratio Gauge
        fig = go.Figure(go.Indicator(
            mode = "gauge+number+delta",
            value = 1.67,
            domain = {'x': [0, 1], 'y': [0, 1]},
            title = {'text': "Sharpe Ratio"},
            delta = {'reference': 1.50},
            gauge = {
                'axis': {'range': [None, 3]},
                'bar': {'color': "darkgreen"},
                'steps': [
                    {'range': [0, 1], 'color': "lightgray"},
                    {'range': [1, 2], 'color': "gray"}],
                'threshold': {
                    'line': {'color': "red", 'width': 4},
                    'thickness': 0.75,
                    'value': 1.50}}))
        fig.update_layout(height=200, margin=dict(l=0, r=0, t=30, b=0))
        st.plotly_chart(fig, use_container_width=True)
    
    with col3:
        # Hit Rate Gauge
        fig = go.Figure(go.Indicator(
            mode = "gauge+number+delta",
            value = 68.3,
            domain = {'x': [0, 1], 'y': [0, 1]},
            title = {'text': "Hit Rate (%)"},
            delta = {'reference': 65.0},
            gauge = {
                'axis': {'range': [None, 100]},
                'bar': {'color': "darkorange"},
                'steps': [
                    {'range': [0, 50], 'color': "lightgray"},
                    {'range': [50, 80], 'color': "gray"}],
                'threshold': {
                    'line': {'color': "red", 'width': 4},
                    'thickness': 0.75,
                    'value': 65}}))
        fig.update_layout(height=200, margin=dict(l=0, r=0, t=30, b=0))
        st.plotly_chart(fig, use_container_width=True)
    
    # Full KPI table
    st.dataframe(df_kpis, use_container_width=True)
    
    # TCA KPIs
    st.subheader("⚡ Transaction Cost Analysis KPIs")
    
    tca_kpis = {
        'Metric': ['Implementation Shortfall', 'Market Impact', 'Timing Cost', 'Fill Ratio'],
        'Current (bps)': [8.2, 5.1, -2.3, 98.5],
        'Target (bps)': [10.0, 6.0, 0.0, 95.0],
        'Best (bps)': [6.8, 4.2, -3.1, 99.2],
        'Status': ['🟢', '🟢', '🟢', '🟢']
    }
    
    df_tca = pd.DataFrame(tca_kpis)
    st.dataframe(df_tca, use_container_width=True)
    
    # Risk KPIs
    st.subheader("⚠️ Risk Management KPIs")
    
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.metric("VaR Breaches", "2", "this quarter")
    
    with col2:
        st.metric("Avg Intraday DD", "1.2%", "vs 2.0% limit")
    
    with col3:
        st.metric("Model Uptime", "99.7%", "vs 99.5% target")
    
    with col4:
        st.metric("Alert Response", "45s", "avg response time")
    
    # Automation ROI KPIs
    st.subheader("🧩 Royal Legend Automation KPIs")
    
    automation_kpis = {
        'Department': ['Sales', 'Operations', 'Finance', 'Marketing', 'Overall'],
        'Time Saved (hrs)': [45, 67, 23, 34, 187],
        'Cost Avoided ($)': [4500, 6700, 2300, 3400, 18700],
        'ROI (%)': [280, 420, 190, 240, 340],
        'Target ROI (%)': [200, 300, 150, 200, 250]
    }
    
    df_auto = pd.DataFrame(automation_kpis)
    
    fig = px.bar(df_auto, x='Department', y=['ROI (%)', 'Target ROI (%)'], 
                title="Automation ROI vs Target", barmode='group')
    st.plotly_chart(fig, use_container_width=True)
    
    # OKRs tracking
    st.subheader("🎯 Quarterly OKRs Progress")
    
    okrs = [
        {
            "objective": "Achieve 20% CAGR with Sharpe > 1.5",
            "key_results": [
                {"kr": "CAGR ≥ 20%", "current": 18.7, "target": 20.0, "progress": 93.5},
                {"kr": "Sharpe Ratio ≥ 1.5", "current": 1.67, "target": 1.5, "progress": 111.3},
                {"kr": "Max DD ≤ 5%", "current": 4.2, "target": 5.0, "progress": 84.0}
            ]
        },
        {
            "objective": "Optimize execution costs and latency",
            "key_results": [
                {"kr": "Avg latency ≤ 50ms", "current": 12, "target": 50, "progress": 240.0},
                {"kr": "Implementation shortfall ≤ 10bps", "current": 8.2, "target": 10.0, "progress": 122.0},
                {"kr": "Fill ratio ≥ 95%", "current": 98.5, "target": 95.0, "progress": 103.7}
            ]
        },
        {
            "objective": "Scale Royal Legend automation to 15 workflows",
            "key_results": [
                {"kr": "Deploy 15 active workflows", "current": 12, "target": 15, "progress": 80.0},
                {"kr": "Achieve 350% automation ROI", "current": 340, "target": 350, "progress": 97.1},
                {"kr": "95% workflow success rate", "current": 94.7, "target": 95.0, "progress": 99.7}
            ]
        }
    ]
    
    for i, okr in enumerate(okrs):
        with st.expander(f"OKR {i+1}: {okr['objective']}"):
            for kr in okr['key_results']:
                progress_color = "🟢" if kr['progress'] >= 100 else "🟡" if kr['progress'] >= 80 else "🔴"
                st.progress(min(kr['progress']/100, 1.0))
                st.markdown(f"{progress_color} **{kr['kr']}**: {kr['current']} / {kr['target']} ({kr['progress']:.1f}%)")
    
    # Performance attribution
    st.subheader("📊 Performance Attribution")
    
    attribution_data = {
        'Source': ['Strategy Alpha', 'Asset Selection', 'Market Timing', 'Execution', 'Costs'],
        'Contribution (%)': [12.3, 4.8, 2.1, -0.5, -1.0],
        'Target (%)': [10.0, 5.0, 3.0, -1.0, -1.5]
    }
    
    df_attr = pd.DataFrame(attribution_data)
    
    fig = go.Figure()
    fig.add_trace(go.Bar(name='Actual', x=df_attr['Source'], y=df_attr['Contribution (%)']))
    fig.add_trace(go.Bar(name='Target', x=df_attr['Source'], y=df_attr['Target (%)']))
    
    fig.update_layout(title="Performance Attribution vs Target", barmode='group')
    st.plotly_chart(fig, use_container_width=True)
    
    # Monthly scorecard
    st.subheader("📅 Monthly Scorecard")
    
    scorecard = pd.DataFrame([
        {"Month": "Jun 2024", "CAGR": 16.2, "Sharpe": 1.45, "DD": -3.8, "Hit Rate": 65.2, "Score": 8.2},
        {"Month": "Jul 2024", "CAGR": 19.1, "Sharpe": 1.62, "DD": -4.1, "Hit Rate": 67.8, "Score": 8.7},
        {"Month": "Aug 2024", "CAGR": 18.7, "Sharpe": 1.67, "DD": -4.2, "Hit Rate": 68.3, "Score": 8.9}
    ])
    
    st.dataframe(scorecard, use_container_width=True)

# Footer with system info
st.sidebar.markdown("---")
st.sidebar.markdown("**🧭 AI Wealth System v2.0**")
st.sidebar.markdown("**🏢 Royal Legend JSC**")
st.sidebar.markdown(f"**🕒 {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}**")
st.sidebar.markdown("**📊 Real-time Command Center**")

# Dark mode toggle
st.sidebar.markdown("---")
if st.sidebar.checkbox("🌙 Dark Mode", value=True):
    st.sidebar.success("Dark mode enabled")
else:
    st.sidebar.info("Light mode enabled")