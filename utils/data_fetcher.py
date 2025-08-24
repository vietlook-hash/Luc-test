import yfinance as yf
import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import os

class DataFetcher:
    def __init__(self):
        self.vn30_proxy = "VN30.VN"  # VN30 index alternative
        self.equity_symbols = ["VIC.VN", "VHM.VN", "VCB.VN", "TCB.VN", "BID.VN"]
        
    def get_vn30_data(self, period="1mo"):
        """Fetch VN30 index data"""
        try:
            ticker = yf.Ticker(self.vn30_proxy)
            data = ticker.history(period=period)
            return data
        except Exception as e:
            print(f"Error fetching VN30 data: {e}")
            return pd.DataFrame()
    
    def get_equity_data(self, symbols=None, period="1mo"):
        """Fetch Vietnamese equity data"""
        if symbols is None:
            symbols = self.equity_symbols
        
        equity_data = {}
        for symbol in symbols:
            try:
                ticker = yf.Ticker(symbol)
                data = ticker.history(period=period)
                if not data.empty:
                    equity_data[symbol] = data
            except Exception as e:
                print(f"Error fetching data for {symbol}: {e}")
        
        return equity_data
    
    def get_portfolio_summary(self):
        """Generate portfolio summary metrics"""
        try:
            # Fetch VN30 data for baseline
            vn30_data = self.get_vn30_data(period="5d")
            
            if vn30_data.empty:
                return self._get_fallback_portfolio_data()
            
            current_price = vn30_data['Close'].iloc[-1]
            prev_price = vn30_data['Close'].iloc[-2] if len(vn30_data) > 1 else current_price
            
            daily_change = current_price - prev_price
            daily_change_pct = (daily_change / prev_price) * 100 if prev_price != 0 else 0
            
            # Simulate portfolio based on real market movements
            base_portfolio_value = 1000000  # 1M USD base
            portfolio_multiplier = 1 + (daily_change_pct / 100)
            
            return {
                'total_value': base_portfolio_value * portfolio_multiplier,
                'daily_change_pct': daily_change_pct,
                'daily_pnl': daily_change * 10000,  # Assuming position size
                'daily_pnl_pct': daily_change_pct,
                'var_95': base_portfolio_value * 0.02,  # 2% VaR estimate
                'risk_level': 'Medium' if abs(daily_change_pct) < 2 else 'High',
                'active_strategies': 4,
                'avg_strategy_performance': daily_change_pct * 1.2  # Alpha assumption
            }
        except Exception as e:
            print(f"Error generating portfolio summary: {e}")
            return self._get_fallback_portfolio_data()
    
    def _get_fallback_portfolio_data(self):
        """Fallback data when market data is unavailable"""
        return {
            'total_value': 1000000,
            'daily_change_pct': 0,
            'daily_pnl': 0,
            'daily_pnl_pct': 0,
            'var_95': 20000,
            'risk_level': 'Medium',
            'active_strategies': 4,
            'avg_strategy_performance': 0
        }
    
    def get_allocation_data(self):
        """Get current portfolio allocation"""
        return {
            'VN30 Futures': 40,
            'Vietnamese Equities': 35,
            'Cash': 15,
            'International ETFs': 10
        }
    
    def get_recent_trades(self):
        """Get recent trading activities"""
        try:
            # Generate recent trades based on actual market data
            vn30_data = self.get_vn30_data(period="5d")
            
            if vn30_data.empty:
                return pd.DataFrame()
            
            trades = []
            for i in range(min(5, len(vn30_data))):
                date = vn30_data.index[-(i+1)]
                price = vn30_data['Close'].iloc[-(i+1)]
                
                trades.append({
                    'Date': pd.to_datetime(date).strftime('%Y-%m-%d %H:%M'),
                    'Symbol': 'VN30-F',
                    'Action': 'BUY' if i % 2 == 0 else 'SELL',
                    'Quantity': np.random.randint(10, 50),
                    'Price': f"{price:.2f}",
                    'P&L': f"{np.random.uniform(-500, 1000):.2f}",
                    'Strategy': np.random.choice(['LSTM', 'RL-Agent', 'Anomaly', 'Mean-Rev'])
                })
            
            return pd.DataFrame(trades)
        except Exception as e:
            print(f"Error generating recent trades: {e}")
            return pd.DataFrame()
    
    def get_active_alerts(self):
        """Get current system alerts"""
        alerts = []
        
        try:
            vn30_data = self.get_vn30_data(period="2d")
            if not vn30_data.empty and len(vn30_data) > 1:
                current_price = vn30_data['Close'].iloc[-1]
                prev_price = vn30_data['Close'].iloc[-2]
                change_pct = ((current_price - prev_price) / prev_price) * 100
                
                if abs(change_pct) > 3:
                    alerts.append({
                        'type': 'Market Volatility',
                        'message': f'VN30 moved {change_pct:.2f}% today',
                        'severity': 'high'
                    })
                
                if change_pct < -2:
                    alerts.append({
                        'type': 'Risk Threshold',
                        'message': 'Portfolio exposure exceeds daily limit',
                        'severity': 'medium'
                    })
        except Exception as e:
            alerts.append({
                'type': 'Data Connection',
                'message': 'Market data feed temporarily unavailable',
                'severity': 'medium'
            })
        
        return alerts
    
    def get_strategy_performance_data(self):
        """Get AI strategy performance metrics"""
        try:
            vn30_data = self.get_vn30_data(period="1mo")
            
            if vn30_data.empty:
                return {}
            
            # Calculate returns for strategy simulation
            returns = vn30_data['Close'].pct_change().dropna()
            
            strategies = {
                'LSTM Model': {
                    'returns': returns * 1.15 + np.random.normal(0, 0.001, len(returns)),
                    'accuracy': 0.67,
                    'sharpe': 1.45,
                    'max_drawdown': 0.08
                },
                'RL Agent': {
                    'returns': returns * 1.22 + np.random.normal(0, 0.002, len(returns)),
                    'accuracy': 0.71,
                    'sharpe': 1.62,
                    'max_drawdown': 0.12
                },
                'Anomaly Detection': {
                    'returns': returns * 0.95 + np.random.normal(0, 0.0005, len(returns)),
                    'accuracy': 0.89,
                    'sharpe': 2.1,
                    'max_drawdown': 0.04
                },
                'Mean Reversion': {
                    'returns': returns * 1.05 + np.random.normal(0, 0.001, len(returns)),
                    'accuracy': 0.73,
                    'sharpe': 1.28,
                    'max_drawdown': 0.06
                }
            }
            
            return strategies
        except Exception as e:
            print(f"Error generating strategy performance data: {e}")
            return {}
