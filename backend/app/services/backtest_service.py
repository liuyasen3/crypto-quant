"""
回测服务 - 基于Backtrader
"""
import backtrader as bt
import pandas as pd
from datetime import datetime
from typing import Dict, Any, Optional
import logging
import json

logger = logging.getLogger(__name__)


class BacktestService:
    """回测服务"""
    
    @staticmethod
    def run_backtest(
        strategy_class,
        data: pd.DataFrame,
        initial_cash: float = 100000.0,
        commission: float = 0.001,
        strategy_params: Optional[Dict] = None
    ) -> Dict[str, Any]:
        """
        运行回测
        
        Args:
            strategy_class: 策略类
            data: 历史数据DataFrame，必须包含列: datetime, open, high, low, close, volume
            initial_cash: 初始资金
            commission: 手续费率
            strategy_params: 策略参数
        """
        try:
            # 创建Cerebro引擎
            cerebro = bt.Cerebro()
            
            # 准备数据
            data['datetime'] = pd.to_datetime(data['datetime'])
            data.set_index('datetime', inplace=True)
            
            # 转换为Backtrader数据格式
            feed = bt.feeds.PandasData(
                dataname=data,
                datetime=None,
                open=0,
                high=1,
                low=2,
                close=3,
                volume=4,
                openinterest=-1
            )
            
            cerebro.adddata(feed)
            
            # 添加策略
            if strategy_params:
                cerebro.addstrategy(strategy_class, **strategy_params)
            else:
                cerebro.addstrategy(strategy_class)
            
            # 设置初始资金
            cerebro.broker.setcash(initial_cash)
            
            # 设置手续费
            cerebro.broker.setcommission(commission=commission)
            
            # 添加分析器
            cerebro.addanalyzer(bt.analyzers.SharpeRatio, _name='sharpe')
            cerebro.addanalyzer(bt.analyzers.DrawDown, _name='drawdown')
            cerebro.addanalyzer(bt.analyzers.Returns, _name='returns')
            cerebro.addanalyzer(bt.analyzers.TradeAnalyzer, _name='trades')
            
            # 运行回测
            logger.info("开始回测...")
            results = cerebro.run()
            strategy_result = results[0]
            
            # 获取最终价值
            final_value = cerebro.broker.getvalue()
            
            # 获取分析结果
            sharpe = strategy_result.analyzers.sharpe.get_analysis()
            drawdown = strategy_result.analyzers.drawdown.get_analysis()
            returns = strategy_result.analyzers.returns.get_analysis()
            trades = strategy_result.analyzers.trades.get_analysis()
            
            # 计算指标
            total_return = (final_value - initial_cash) / initial_cash * 100
            max_drawdown = drawdown.get('max', {}).get('drawdown', 0)
            sharpe_ratio = sharpe.get('sharperatio', 0)
            
            # 计算胜率
            total_trades = trades.get('total', {}).get('total', 0)
            won_trades = trades.get('won', {}).get('total', 0)
            win_rate = (won_trades / total_trades * 100) if total_trades > 0 else 0
            
            # 获取权益曲线（简化版本，使用最终价值）
            equity_curve = []
            # 注意：backtrader不直接提供权益曲线，这里简化处理
            # 实际项目中可以通过添加观察者(Observer)来记录权益曲线
            equity_curve.append({
                "date": data.index[0].isoformat() if len(data) > 0 else None,
                "value": initial_cash
            })
            equity_curve.append({
                "date": data.index[-1].isoformat() if len(data) > 0 else None,
                "value": final_value
            })
            
            result = {
                "initial_cash": initial_cash,
                "final_value": final_value,
                "total_return": round(total_return, 2),
                "max_drawdown": round(max_drawdown, 2),
                "sharpe_ratio": round(sharpe_ratio, 3) if sharpe_ratio else 0,
                "win_rate": round(win_rate, 2),
                "total_trades": total_trades,
                "won_trades": won_trades,
                "lost_trades": trades.get('lost', {}).get('total', 0),
                "equity_curve": equity_curve,
                "detailed_metrics": {
                    "sharpe": sharpe,
                    "drawdown": drawdown,
                    "returns": returns,
                    "trades": trades
                }
            }
            
            logger.info(f"回测完成: 总收益率 {total_return:.2f}%, 最大回撤 {max_drawdown:.2f}%")
            return result
            
        except Exception as e:
            logger.error(f"回测失败: {e}")
            raise

