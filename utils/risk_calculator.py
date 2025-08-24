import numpy as np
import pandas as pd
from scipy import stats
import math

class RiskCalculator:
    def __init__(self):
        self.confidence_levels = [0.95, 0.99]
        
    def calculate_var(self, returns, confidence_level=0.95):
        """Calculate Value at Risk"""
        if len(returns) == 0:
            return 0
        
        var = np.percentile(returns, (1 - confidence_level) * 100)
        return abs(var)
    
    def calculate_cvar(self, returns, confidence_level=0.95):
        """Calculate Conditional Value at Risk (Expected Shortfall)"""
        if len(returns) == 0:
            return 0
        
        var = self.calculate_var(returns, confidence_level)
        cvar = returns[returns <= -var].mean()
        return abs(cvar) if not np.isnan(cvar) else var
    
    def calculate_kelly_criterion(self, win_prob, avg_win, avg_loss):
        """Calculate Kelly Criterion for position sizing"""
        if avg_loss == 0:
            return 0
        
        win_loss_ratio = avg_win / abs(avg_loss)
        kelly_fraction = (win_prob * win_loss_ratio - (1 - win_prob)) / win_loss_ratio
        
        # Cap Kelly at 25% for safety
        return max(0, min(0.25, kelly_fraction))
    
    def calculate_sharpe_ratio(self, returns, risk_free_rate=0.02):
        """Calculate Sharpe Ratio"""
        if len(returns) == 0 or np.std(returns) == 0:
            return 0
        
        excess_returns = returns.mean() * 252 - risk_free_rate  # Annualized
        volatility = returns.std() * np.sqrt(252)  # Annualized
        
        return excess_returns / volatility
    
    def calculate_max_drawdown(self, price_series):
        """Calculate Maximum Drawdown"""
        if len(price_series) == 0:
            return 0
        
        cumulative = (1 + price_series).cumprod()
        running_max = cumulative.expanding().max()
        drawdown = (cumulative - running_max) / running_max
        
        return abs(drawdown.min())
    
    def calculate_beta(self, asset_returns, market_returns):
        """Calculate Beta relative to market"""
        if len(asset_returns) == 0 or len(market_returns) == 0:
            return 1.0
        
        covariance = np.cov(asset_returns, market_returns)[0][1]
        market_variance = np.var(market_returns)
        
        if market_variance == 0:
            return 1.0
        
        return covariance / market_variance
    
    def calculate_position_size(self, account_balance, risk_per_trade, entry_price, stop_loss):
        """Calculate position size based on risk management rules"""
        if stop_loss >= entry_price or risk_per_trade <= 0:
            return 0
        
        risk_amount = account_balance * risk_per_trade
        price_risk = entry_price - stop_loss
        position_size = risk_amount / price_risk
        
        return position_size
    
    def get_risk_metrics(self, returns_data, portfolio_value):
        """Calculate comprehensive risk metrics"""
        if len(returns_data) == 0:
            return self._get_fallback_risk_metrics()
        
        returns = pd.Series(returns_data)
        
        metrics = {
            'var_95': self.calculate_var(returns, 0.95) * portfolio_value,
            'var_99': self.calculate_var(returns, 0.99) * portfolio_value,
            'cvar_95': self.calculate_cvar(returns, 0.95) * portfolio_value,
            'cvar_99': self.calculate_cvar(returns, 0.99) * portfolio_value,
            'sharpe_ratio': self.calculate_sharpe_ratio(returns),
            'max_drawdown': self.calculate_max_drawdown(returns),
            'volatility': returns.std() * np.sqrt(252),  # Annualized
            'skewness': stats.skew(returns),
            'kurtosis': stats.kurtosis(returns)
        }
        
        return metrics
    
    def _get_fallback_risk_metrics(self):
        """Fallback risk metrics when data is unavailable"""
        return {
            'var_95': 0,
            'var_99': 0,
            'cvar_95': 0,
            'cvar_99': 0,
            'sharpe_ratio': 0,
            'max_drawdown': 0,
            'volatility': 0,
            'skewness': 0,
            'kurtosis': 0
        }
    
    def assess_risk_level(self, metrics):
        """Assess overall risk level based on metrics"""
        risk_score = 0
        
        # Volatility component
        if metrics['volatility'] > 0.3:
            risk_score += 3
        elif metrics['volatility'] > 0.2:
            risk_score += 2
        elif metrics['volatility'] > 0.1:
            risk_score += 1
        
        # Drawdown component
        if metrics['max_drawdown'] > 0.2:
            risk_score += 3
        elif metrics['max_drawdown'] > 0.1:
            risk_score += 2
        elif metrics['max_drawdown'] > 0.05:
            risk_score += 1
        
        # Sharpe ratio component (lower is riskier)
        if metrics['sharpe_ratio'] < 0.5:
            risk_score += 2
        elif metrics['sharpe_ratio'] < 1.0:
            risk_score += 1
        
        if risk_score >= 6:
            return "High"
        elif risk_score >= 3:
            return "Medium"
        else:
            return "Low"
