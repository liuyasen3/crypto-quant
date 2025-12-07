"""
Pydantic数据模式定义
"""
from pydantic import BaseModel, Field
from typing import Optional, List, Dict, Any
from datetime import datetime


# 账户相关
class AccountBase(BaseModel):
    name: str
    exchange: str = "binance"
    api_key: Optional[str] = None
    api_secret: Optional[str] = None
    is_active: bool = True


class AccountCreate(AccountBase):
    pass


class AccountUpdate(BaseModel):
    name: Optional[str] = None
    api_key: Optional[str] = None
    api_secret: Optional[str] = None
    is_active: Optional[bool] = None


class Account(AccountBase):
    id: int
    balance: float
    created_at: datetime
    updated_at: datetime
    
    class Config:
        from_attributes = True


# 策略相关
class StrategyBase(BaseModel):
    name: str
    description: Optional[str] = None
    strategy_type: str
    code: Optional[str] = None
    params: Optional[str] = None


class StrategyCreate(StrategyBase):
    pass


class StrategyUpdate(BaseModel):
    name: Optional[str] = None
    description: Optional[str] = None
    code: Optional[str] = None
    params: Optional[str] = None
    is_active: Optional[bool] = None


class Strategy(StrategyBase):
    id: int
    is_active: bool
    created_at: datetime
    updated_at: datetime
    
    class Config:
        from_attributes = True


# 回测相关
class BacktestBase(BaseModel):
    strategy_id: int
    name: Optional[str] = None
    symbol: str
    start_date: datetime
    end_date: datetime
    initial_capital: float = 100000.0


class BacktestCreate(BacktestBase):
    pass


class Backtest(BacktestBase):
    id: int
    final_value: Optional[float] = None
    total_return: Optional[float] = None
    max_drawdown: Optional[float] = None
    sharpe_ratio: Optional[float] = None
    win_rate: Optional[float] = None
    total_trades: int = 0
    status: str
    created_at: datetime
    completed_at: Optional[datetime] = None
    
    class Config:
        from_attributes = True


class BacktestResult(BaseModel):
    backtest_id: int
    metrics: Dict[str, Any]
    trades: List[Dict[str, Any]]
    equity_curve: List[Dict[str, Any]]


# 订单相关
class OrderBase(BaseModel):
    account_id: int
    symbol: str
    side: str
    order_type: str = "market"
    quantity: float
    price: Optional[float] = None
    strategy_id: Optional[int] = None


class OrderCreate(OrderBase):
    pass


class Order(OrderBase):
    id: int
    order_id: Optional[str] = None
    status: str
    filled_quantity: float
    filled_price: Optional[float] = None
    commission: float
    created_at: datetime
    updated_at: datetime
    
    class Config:
        from_attributes = True


# 持仓相关
class Position(BaseModel):
    id: int
    account_id: int
    symbol: str
    quantity: float
    avg_price: Optional[float] = None
    current_price: Optional[float] = None
    unrealized_pnl: float
    updated_at: datetime
    
    class Config:
        from_attributes = True


# 市场数据相关
class MarketDataRequest(BaseModel):
    symbol: str
    timeframe: str = "1d"
    start_date: Optional[datetime] = None
    end_date: Optional[datetime] = None
    limit: int = 100


class MarketData(BaseModel):
    symbol: str
    timeframe: str
    open_time: datetime
    open_price: float
    high_price: float
    low_price: float
    close_price: float
    volume: float
    
    class Config:
        from_attributes = True

