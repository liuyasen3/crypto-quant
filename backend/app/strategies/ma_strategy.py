"""
移动平均线策略
"""
import backtrader as bt


class MAStrategy(bt.Strategy):
    """简单移动平均线策略 - 金叉死叉策略"""
    
    params = (
        ('ma_period_short', 10),  # 短期均线周期
        ('ma_period_long', 30),   # 长期均线周期
    )
    
    def __init__(self):
        """初始化指标"""
        self.ma_short = bt.indicators.SMA(
            self.datas[0].close, 
            period=self.params.ma_period_short
        )
        self.ma_long = bt.indicators.SMA(
            self.datas[0].close, 
            period=self.params.ma_period_long
        )
        self.order = None
        self.buyprice = None
        self.buycomm = None
        
    def log(self, txt, dt=None):
        """日志记录"""
        dt = dt or self.datas[0].datetime.date(0)
        print(f'{dt.isoformat()}, {txt}')
    
    def notify_order(self, order):
        """订单状态通知"""
        if order.status in [order.Submitted, order.Accepted]:
            return
        
        if order.status in [order.Completed]:
            if order.isbuy():
                self.log(f'买入执行, 价格: {order.executed.price:.2f}, '
                        f'成本: {order.executed.value:.2f}, 手续费: {order.executed.comm:.2f}')
                self.buyprice = order.executed.price
                self.buycomm = order.executed.comm
            else:
                self.log(f'卖出执行, 价格: {order.executed.price:.2f}, '
                        f'成本: {order.executed.value:.2f}, 手续费: {order.executed.comm:.2f}')
        
        elif order.status in [order.Canceled, order.Margin, order.Rejected]:
            self.log('订单取消/保证金不足/拒绝')
        
        self.order = None
    
    def notify_trade(self, trade):
        """交易通知"""
        if not trade.isclosed:
            return
        self.log(f'交易利润, 毛利润: {trade.pnl:.2f}, 净利润: {trade.pnlcomm:.2f}')
    
    def next(self):
        """策略逻辑 - 每个bar执行一次"""
        if self.order:
            return
        
        if not self.position:
            # 没有持仓时，检查买入信号
            # 金叉：短期均线上穿长期均线
            if self.ma_short[0] > self.ma_long[0] and self.ma_short[-1] <= self.ma_long[-1]:
                self.log(f'买入信号, 短期MA: {self.ma_short[0]:.2f}, 长期MA: {self.ma_long[0]:.2f}')
                self.order = self.buy()
        else:
            # 有持仓时，检查卖出信号
            # 死叉：短期均线下穿长期均线
            if self.ma_short[0] < self.ma_long[0] and self.ma_short[-1] >= self.ma_long[-1]:
                self.log(f'卖出信号, 短期MA: {self.ma_short[0]:.2f}, 长期MA: {self.ma_long[0]:.2f}')
                self.order = self.sell()

