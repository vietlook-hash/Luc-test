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
from utils.strategy_analyzer import StrategyAnalyzer

# Initialize utilities
data_fetcher = DataFetcher()
strategy_analyzer = StrategyAnalyzer()

st.title("🤖 AI Strategy Performance")
st.markdown("Monitor and analyze AI trading strategy performance")

# Get strategy performance data
vn30_data = data_fetcher.get_vn30_data(period="3mo")

if not vn30_data.empty:
    strategy_comparison = strategy_analyzer.compare_strategies(vn30_data)
    
    # Strategy overview cards
    st.subheader("Strategy Performance Overview")
    
    cols = st.columns(len(strategy_comparison))
    
    for i, (strategy, metrics) in enumerate(strategy_comparison.items()):
        with cols[i]:
            total_return_pct = metrics['total_return'] * 100
            color = "normal"
            if total_return_pct > 5:
                color = "inverse"
            elif total_return_pct < -2:
                color = "off"
            
            st.metric(
                label=strategy,
                value=f"{total_return_pct:.1f}%",
                delta=f"Sharpe: {metrics['sharpe_ratio']:.2f}"
            )
            
            st.write(f"Win Rate: {metrics['win_rate']:.1%}")
            st.write(f"Max DD: {metrics['max_drawdown']:.1%}")
    
    # Detailed performance comparison
    st.markdown("---")
    st.subheader("Detailed Strategy Comparison")
    
    tab1, tab2, tab3 = st.tabs(["Performance Metrics", "Returns Analysis", "Risk Analysis"])
    
    with tab1:
        # Create comparison dataframe
        comparison_df = pd.DataFrame([
            {
                'Strategy': strategy,
                'Total Return (%)': f"{metrics['total_return']*100:.2f}",
                'Win Rate (%)': f"{metrics['win_rate']*100:.1f}",
                'Sharpe Ratio': f"{metrics['sharpe_ratio']:.2f}",
                'Max Drawdown (%)': f"{metrics['max_drawdown']*100:.1f}",
                'Volatility (%)': f"{metrics['volatility']*100:.1f}",
                'Total Trades': metrics['total_trades']
            }
            for strategy, metrics in strategy_comparison.items()
        ])
        
        st.dataframe(comparison_df, use_container_width=True)
        
        # Performance ranking
        st.subheader("Strategy Rankings")
        
        col1, col2 = st.columns(2)
        
        with col1:
            st.markdown("**By Sharpe Ratio**")
            sharpe_ranking = sorted(strategy_comparison.items(), 
                                  key=lambda x: x[1]['sharpe_ratio'], reverse=True)
            for i, (strategy, metrics) in enumerate(sharpe_ranking):
                st.write(f"{i+1}. {strategy}: {metrics['sharpe_ratio']:.2f}")
        
        with col2:
            st.markdown("**By Total Return**")
            return_ranking = sorted(strategy_comparison.items(), 
                                  key=lambda x: x[1]['total_return'], reverse=True)
            for i, (strategy, metrics) in enumerate(return_ranking):
                st.write(f"{i+1}. {strategy}: {metrics['total_return']*100:.1f}%")
    
    with tab2:
        st.subheader("Cumulative Returns Comparison")
        
        # Calculate cumulative returns for each strategy
        fig = go.Figure()
        
        for strategy, metrics in strategy_comparison.items():
            # Generate strategy signals and returns
            signals = strategy_analyzer.generate_strategy_signals(vn30_data, strategy)
            returns = vn30_data['Close'].pct_change().fillna(0)
            strategy_returns = signals.shift(1) * returns
            cumulative_returns = (1 + strategy_returns.fillna(0)).cumprod()
            
            fig.add_trace(go.Scatter(
                x=cumulative_returns.index,
                y=cumulative_returns,
                mode='lines',
                name=strategy,
                line=dict(width=2)
            ))
        
        # Add benchmark
        benchmark_returns = (1 + returns).cumprod()
        fig.add_trace(go.Scatter(
            x=benchmark_returns.index,
            y=benchmark_returns,
            mode='lines',
            name='VN30 Benchmark',
            line=dict(color='gray', dash='dash', width=1)
        ))
        
        fig.update_layout(
            title="Cumulative Returns Comparison",
            xaxis_title="Date",
            yaxis_title="Cumulative Return",
            height=500
        )
        st.plotly_chart(fig, use_container_width=True)
        
        # Rolling performance
        st.subheader("Rolling 30-Day Performance")
        
        rolling_performance = {}
        for strategy, metrics in strategy_comparison.items():
            signals = strategy_analyzer.generate_strategy_signals(vn30_data, strategy)
            returns = vn30_data['Close'].pct_change().fillna(0)
            strategy_returns = signals.shift(1) * returns
            rolling_perf = strategy_returns.rolling(window=30).sum()
            rolling_performance[strategy] = rolling_perf
        
        rolling_df = pd.DataFrame(rolling_performance)
        
        fig = px.line(
            rolling_df,
            title="30-Day Rolling Performance",
            labels={'value': 'Rolling Return', 'index': 'Date'}
        )
        fig.update_layout(height=400)
        st.plotly_chart(fig, use_container_width=True)
    
    with tab3:
        st.subheader("Risk-Return Analysis")
        
        # Risk-return scatter plot
        risk_return_data = []
        for strategy, metrics in strategy_comparison.items():
            risk_return_data.append({
                'Strategy': strategy,
                'Return': metrics['total_return'] * 100,
                'Volatility': metrics['volatility'] * 100,
                'Sharpe': metrics['sharpe_ratio']
            })
        
        risk_return_df = pd.DataFrame(risk_return_data)
        
        fig = px.scatter(
            risk_return_df,
            x='Volatility',
            y='Return',
            size='Sharpe',
            color='Sharpe',
            hover_name='Strategy',
            title="Risk-Return Profile",
            labels={'Volatility': 'Volatility (%)', 'Return': 'Total Return (%)'},
            color_continuous_scale='Viridis'
        )
        fig.update_layout(height=400)
        st.plotly_chart(fig, use_container_width=True)
        
        # Drawdown analysis
        st.subheader("Maximum Drawdown Comparison")
        
        drawdown_data = {
            'Strategy': list(strategy_comparison.keys()),
            'Max Drawdown (%)': [metrics['max_drawdown']*100 for metrics in strategy_comparison.values()]
        }
        
        fig = px.bar(
            drawdown_data,
            x='Strategy',
            y='Max Drawdown (%)',
            title="Maximum Drawdown by Strategy",
            color='Max Drawdown (%)',
            color_continuous_scale='Reds'
        )
        fig.update_layout(height=400)
        st.plotly_chart(fig, use_container_width=True)
    
    # Strategy recommendations
    st.markdown("---")
    st.subheader("AI Strategy Recommendations")
    
    recommendations = strategy_analyzer.get_strategy_recommendations(strategy_comparison)
    
    for rec in recommendations:
        if rec['type'] == 'High Risk Alert':
            st.error(f"🚨 **{rec['type']}**: {rec['strategy']} - {rec['metric']} | Action: {rec['action']}")
        elif 'Best' in rec['type']:
            st.success(f"✅ **{rec['type']}**: {rec['strategy']} - {rec['metric']} | Action: {rec['action']}")
        else:
            st.info(f"ℹ️ **{rec['type']}**: {rec['strategy']} - {rec['metric']} | Action: {rec['action']}")
    
    # Optimal allocation
    st.subheader("Recommended Strategy Allocation")
    
    col1, col2 = st.columns(2)
    
    with col1:
        risk_tolerance = st.selectbox(
            "Risk Tolerance",
            ["low", "medium", "high"],
            index=1
        )
    
    allocation = strategy_analyzer.generate_portfolio_allocation(strategy_comparison, risk_tolerance)
    
    if allocation:
        with col2:
            fig = px.pie(
                values=list(allocation.values()),
                names=list(allocation.keys()),
                title=f"Optimal Allocation ({risk_tolerance.title()} Risk)"
            )
            fig.update_layout(height=300)
            st.plotly_chart(fig, use_container_width=True)
        
        # Allocation table
        allocation_df = pd.DataFrame([
            {'Strategy': strategy, 'Allocation (%)': f"{allocation:.1f}"}
            for strategy, allocation in allocation.items()
        ])
        st.dataframe(allocation_df, use_container_width=True)

else:
    st.error("Unable to load strategy performance data. Please check market data connection.")
