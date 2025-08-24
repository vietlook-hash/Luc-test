# Overview

This is an AI Trading Analytics Dashboard built with Streamlit for monitoring and analyzing VN30 futures, Vietnamese equities, and business automation workflows. The application provides comprehensive portfolio tracking, risk management tools, AI strategy performance analysis, and automation monitoring for Royal Legend JSC operations. It integrates with yfinance for market data and implements various quantitative analysis tools for trading decisions.

# User Preferences

Preferred communication style: Simple, everyday language.

# System Architecture

## Frontend Architecture
The application uses Streamlit as the primary web framework with a multi-page architecture:
- **Main Dashboard**: Central hub displaying key metrics and portfolio overview
- **Portfolio Monitor**: Real-time portfolio tracking and performance visualization
- **Risk Management**: Advanced risk metrics including VaR, CVaR, and position sizing
- **Strategy Performance**: AI trading strategy comparison and analysis
- **Automation Tracker**: Business workflow monitoring and automation metrics

The frontend leverages Plotly for interactive data visualizations and uses caching for performance optimization with `@st.cache_resource` decorators.

## Backend Architecture
The system follows a modular utility-based architecture with three core components:

### Data Layer (`DataFetcher`)
- Handles market data retrieval from Yahoo Finance API
- Manages VN30 index and Vietnamese equity data
- Implements fallback mechanisms for data unavailability
- Provides portfolio summary generation

### Risk Analysis (`RiskCalculator`) 
- Implements quantitative risk metrics (VaR, CVaR, Sharpe ratio)
- Calculates position sizing using Kelly Criterion
- Provides maximum drawdown analysis
- Handles edge cases with zero-length data series

### Strategy Analysis (`StrategyAnalyzer`)
- Generates trading signals for multiple AI strategies (LSTM, RL-Agent, Anomaly Detection, Mean Reversion)
- Calculates comprehensive performance metrics
- Implements strategy comparison functionality
- Provides fallback performance data for error handling

## Data Processing
The system processes financial time series data using pandas and numpy for:
- Return calculations and statistical analysis
- Technical indicator generation (moving averages, z-scores)
- Performance attribution and drawdown analysis
- Signal generation across different trading strategies

## Error Handling
Robust error handling is implemented throughout with:
- Try-catch blocks around external API calls
- Fallback data generation when real data is unavailable
- Graceful degradation for empty datasets
- Comprehensive logging of data fetching errors

# External Dependencies

## Market Data Provider
- **Yahoo Finance (yfinance)**: Primary source for VN30 index and Vietnamese equity market data
- Handles historical price data, volume, and basic financial metrics

## Data Processing Libraries
- **pandas**: Time series data manipulation and analysis
- **numpy**: Numerical computations and statistical operations
- **scipy.stats**: Advanced statistical functions for risk calculations

## Visualization Framework
- **Plotly**: Interactive charts and financial data visualization
- **Streamlit**: Web application framework and UI components

## Mathematical Libraries
- **math**: Basic mathematical operations for financial calculations
- Used for portfolio analytics, risk metrics, and strategy performance calculations

The application is designed to be self-contained with minimal external service dependencies, relying primarily on Yahoo Finance for market data and standard Python libraries for computation and visualization.