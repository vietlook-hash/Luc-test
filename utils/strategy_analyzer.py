import pandas as pd
import numpy as np
from datetime import datetime, timedelta

class StrategyAnalyzer:
    def __init__(self):
        self.strategies = ['LSTM', 'RL-Agent', 'Anomaly', 'Mean-Rev']
        
    def generate_strategy_signals(self, price_data, strategy_type):
        """Generate trading signals for different strategy types"""
        if price_data.empty:
            return pd.Series()
        
        prices = price_data['Close']
        signals = pd.Series(index=prices.index, dtype=float)
        
        if strategy_type == 'LSTM':
            # LSTM-based momentum signals
            returns = prices.pct_change()
            momentum = returns.rolling(window=5).mean()
            signals = np.where(momentum > 0.001, 1, np.where(momentum < -0.001, -1, 0))
            
        elif strategy_type == 'RL-Agent':
            # Reinforcement learning style signals
            sma_short = prices.rolling(window=10).mean()
            sma_long = prices.rolling(window=20).mean()
            signals = np.where(sma_short > sma_long, 1, -1)
            
        elif strategy_type == 'Anomaly':
            # Anomaly detection signals
            returns = prices.pct_change()
            mean_return = returns.rolling(window=20).mean()
            std_return = returns.rolling(window=20).std()
            z_score = (returns - mean_return) / std_return
            signals = np.where(z_score > 2, -1, np.where(z_score < -2, 1, 0))
            
        elif strategy_type == 'Mean-Rev':
            # Mean reversion signals
            sma = prices.rolling(window=15).mean()
            deviation = (prices - sma) / sma
            signals = np.where(deviation > 0.02, -1, np.where(deviation < -0.02, 1, 0))
        
        return pd.Series(signals, index=prices.index)
    
    def calculate_strategy_performance(self, price_data, signals):
        """Calculate performance metrics for a strategy"""
        if price_data.empty or len(signals) == 0:
            return self._get_fallback_performance()
        
        prices = price_data['Close']
        returns = prices.pct_change().fillna(0)
        
        # Calculate strategy returns
        strategy_returns = signals.shift(1) * returns
        strategy_returns = strategy_returns.fillna(0)
        
        # Performance metrics
        total_return = (1 + strategy_returns).prod() - 1
        win_rate = len(strategy_returns[strategy_returns > 0]) / len(strategy_returns[strategy_returns != 0]) if len(strategy_returns[strategy_returns != 0]) > 0 else 0
        avg_win = strategy_returns[strategy_returns > 0].mean() if len(strategy_returns[strategy_returns > 0]) > 0 else 0
        avg_loss = strategy_returns[strategy_returns < 0].mean() if len(strategy_returns[strategy_returns < 0]) > 0 else 0
        
        # Risk metrics
        volatility = strategy_returns.std() * np.sqrt(252)
        sharpe = (strategy_returns.mean() * 252) / volatility if volatility > 0 else 0
        
        # Drawdown calculation
        cumulative = (1 + strategy_returns).cumprod()
        running_max = cumulative.expanding().max()
        drawdown = (cumulative - running_max) / running_max
        max_drawdown = abs(drawdown.min())
        
        return {
            'total_return': total_return,
            'win_rate': win_rate,
            'avg_win': avg_win,
            'avg_loss': avg_loss,
            'volatility': volatility,
            'sharpe_ratio': sharpe,
            'max_drawdown': max_drawdown,
            'total_trades': len(strategy_returns[strategy_returns != 0])
        }
    
    def _get_fallback_performance(self):
        """Fallback performance metrics"""
        return {
            'total_return': 0,
            'win_rate': 0,
            'avg_win': 0,
            'avg_loss': 0,
            'volatility': 0,
            'sharpe_ratio': 0,
            'max_drawdown': 0,
            'total_trades': 0
        }
    
    def compare_strategies(self, price_data):
        """Compare performance across all strategies"""
        if price_data.empty:
            return {}
        
        comparison = {}
        
        for strategy in self.strategies:
            signals = self.generate_strategy_signals(price_data, strategy)
            performance = self.calculate_strategy_performance(price_data, signals)
            comparison[strategy] = performance
        
        return comparison
    
    def get_strategy_recommendations(self, comparison_data):
        """Generate strategy recommendations based on performance"""
        if not comparison_data:
            return []
        
        recommendations = []
        
        # Find best performing strategy by Sharpe ratio
        best_sharpe = max(comparison_data.items(), key=lambda x: x[1]['sharpe_ratio'])
        recommendations.append({
            'type': 'Best Risk-Adjusted Returns',
            'strategy': best_sharpe[0],
            'metric': f"Sharpe: {best_sharpe[1]['sharpe_ratio']:.2f}",
            'action': 'Increase allocation'
        })
        
        # Find strategy with highest win rate
        best_winrate = max(comparison_data.items(), key=lambda x: x[1]['win_rate'])
        recommendations.append({
            'type': 'Highest Win Rate',
            'strategy': best_winrate[0],
            'metric': f"Win Rate: {best_winrate[1]['win_rate']:.1%}",
            'action': 'Consider for consistency'
        })
        
        # Identify high-risk strategies
        for strategy, metrics in comparison_data.items():
            if metrics['max_drawdown'] > 0.15:
                recommendations.append({
                    'type': 'High Risk Alert',
                    'strategy': strategy,
                    'metric': f"Max DD: {metrics['max_drawdown']:.1%}",
                    'action': 'Reduce position size'
                })
        
        return recommendations
    
    def generate_portfolio_allocation(self, comparison_data, risk_tolerance='medium'):
        """Generate optimal portfolio allocation across strategies"""
        if not comparison_data:
            return {}
        
        # Risk-adjusted scoring
        allocations = {}
        total_score = 0
        
        for strategy, metrics in comparison_data.items():
            # Score based on Sharpe ratio and win rate, penalized by drawdown
            score = (metrics['sharpe_ratio'] * 0.4 + 
                    metrics['win_rate'] * 0.4 - 
                    metrics['max_drawdown'] * 0.2)
            
            # Adjust for risk tolerance
            if risk_tolerance == 'low':
                score *= (1 - metrics['volatility'])
            elif risk_tolerance == 'high':
                score *= (1 + metrics['total_return'])
            
            allocations[strategy] = max(0, score)
            total_score += max(0, score)
        
        # Normalize to percentages
        if total_score > 0:
            for strategy in allocations:
                allocations[strategy] = (allocations[strategy] / total_score) * 100
        else:
            # Equal allocation if no clear winner
            equal_weight = 100 / len(comparison_data)
            allocations = {strategy: equal_weight for strategy in comparison_data.keys()}
        
        return allocations
