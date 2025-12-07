"""
数据模型定义
"""
from sqlalchemy import Column, Integer, String, Float, DateTime, Boolean, Text, ForeignKey
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from app.database import Base


class Account(Base):
    """交易账户"""
    __tablename__ = "accounts"
    
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100), nullable=False, comment="账户名称")
    exchange = Column(String(50), default="binance", comment="交易所")
    api_key = Column(String(200), comment="API Key")
    api_secret = Column(String(200), comment="API Secret")
    is_active = Column(Boolean, default=True, comment="是否激活")
    balance = Column(Float, default=0.0, comment="账户余额")
    created_at = Column(DateTime, server_default=func.now())
    updated_at = Column(DateTime, server_default=func.now(), onupdate=func.now())
    
    # 关联关系
    orders = relationship("Order", back_populates="account")
    positions = relationship("Position", back_populates="account")


class Strategy(Base):
    """交易策略"""
    __tablename__ = "strategies"
    
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100), nullable=False, comment="策略名称")
    description = Column(Text, comment="策略描述")
    strategy_type = Column(String(50), comment="策略类型")
    code = Column(Text, comment="策略代码")
    params = Column(Text, comment="策略参数(JSON格式)")
    is_active = Column(Boolean, default=False, comment="是否激活")
    created_at = Column(DateTime, server_default=func.now())
    updated_at = Column(DateTime, server_default=func.now(), onupdate=func.now())
    
    # 关联关系
    backtests = relationship("Backtest", back_populates="strategy")


class Backtest(Base):
    """回测记录"""
    __tablename__ = "backtests"
    
    id = Column(Integer, primary_key=True, index=True)
    strategy_id = Column(Integer, ForeignKey("strategies.id"), nullable=False)
    name = Column(String(100), comment="回测名称")
    symbol = Column(String(50), nullable=False, comment="交易标的")
    start_date = Column(DateTime, nullable=False, comment="开始日期")
    end_date = Column(DateTime, nullable=False, comment="结束日期")
    initial_capital = Column(Float, default=100000.0, comment="初始资金")
    final_value = Column(Float, comment="最终价值")
    total_return = Column(Float, comment="总收益率")
    max_drawdown = Column(Float, comment="最大回撤")
    sharpe_ratio = Column(Float, comment="夏普比率")
    win_rate = Column(Float, comment="胜率")
    total_trades = Column(Integer, default=0, comment="总交易次数")
    result_data = Column(Text, comment="回测结果数据(JSON格式)")
    status = Column(String(20), default="pending", comment="状态: pending/running/completed/failed")
    created_at = Column(DateTime, server_default=func.now())
    completed_at = Column(DateTime, comment="完成时间")
    
    # 关联关系
    strategy = relationship("Strategy", back_populates="backtests")


class Order(Base):
    """交易订单"""
    __tablename__ = "orders"
    
    id = Column(Integer, primary_key=True, index=True)
    account_id = Column(Integer, ForeignKey("accounts.id"), nullable=False)
    order_id = Column(String(100), unique=True, comment="交易所订单ID")
    symbol = Column(String(50), nullable=False, comment="交易对")
    side = Column(String(10), nullable=False, comment="方向: buy/sell")
    order_type = Column(String(20), default="market", comment="订单类型: market/limit")
    quantity = Column(Float, nullable=False, comment="数量")
    price = Column(Float, comment="价格")
    status = Column(String(20), default="pending", comment="状态: pending/filled/cancelled/failed")
    filled_quantity = Column(Float, default=0.0, comment="已成交数量")
    filled_price = Column(Float, comment="成交均价")
    commission = Column(Float, default=0.0, comment="手续费")
    strategy_id = Column(Integer, ForeignKey("strategies.id"), comment="关联策略")
    created_at = Column(DateTime, server_default=func.now())
    updated_at = Column(DateTime, server_default=func.now(), onupdate=func.now())
    
    # 关联关系
    account = relationship("Account", back_populates="orders")


class Position(Base):
    """持仓信息"""
    __tablename__ = "positions"
    
    id = Column(Integer, primary_key=True, index=True)
    account_id = Column(Integer, ForeignKey("accounts.id"), nullable=False)
    symbol = Column(String(50), nullable=False, comment="交易对")
    quantity = Column(Float, default=0.0, comment="持仓数量")
    avg_price = Column(Float, comment="平均成本价")
    current_price = Column(Float, comment="当前价格")
    unrealized_pnl = Column(Float, default=0.0, comment="未实现盈亏")
    updated_at = Column(DateTime, server_default=func.now(), onupdate=func.now())
    
    # 关联关系
    account = relationship("Account", back_populates="positions")


class MarketData(Base):
    """市场数据"""
    __tablename__ = "market_data"
    
    id = Column(Integer, primary_key=True, index=True)
    symbol = Column(String(50), nullable=False, index=True, comment="交易对")
    timeframe = Column(String(20), nullable=False, comment="时间周期: 1m/5m/1h/1d")
    open_time = Column(DateTime, nullable=False, index=True, comment="开盘时间")
    open_price = Column(Float, nullable=False, comment="开盘价")
    high_price = Column(Float, nullable=False, comment="最高价")
    low_price = Column(Float, nullable=False, comment="最低价")
    close_price = Column(Float, nullable=False, comment="收盘价")
    volume = Column(Float, default=0.0, comment="成交量")
    created_at = Column(DateTime, server_default=func.now())

