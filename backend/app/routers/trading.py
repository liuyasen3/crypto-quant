"""
交易路由
"""
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from app.database import get_db
from app import models, schemas
from app.services.binance_service import BinanceService
import logging

router = APIRouter()
logger = logging.getLogger(__name__)


@router.post("/orders", response_model=schemas.Order)
def create_order(order: schemas.OrderCreate, db: Session = Depends(get_db)):
    """创建订单"""
    # 获取账户信息
    account = db.query(models.Account).filter(models.Account.id == order.account_id).first()
    if not account:
        raise HTTPException(status_code=404, detail="账户不存在")
    
    if not account.is_active:
        raise HTTPException(status_code=400, detail="账户未激活")
    
    if not account.api_key or not account.api_secret:
        raise HTTPException(status_code=400, detail="账户API密钥未配置")
    
    try:
        # 初始化币安服务
        binance = BinanceService(
            api_key=account.api_key,
            api_secret=account.api_secret,
            testnet=True  # MVP版本使用测试网
        )
        
        # 下单
        # 转换交易对格式：BTC-USD -> BTCUSDT
        symbol = order.symbol.replace("-USD", "USDT")
        side = "BUY" if order.side == "buy" else "SELL"
        
        if order.order_type == "market":
            result = binance.place_market_order(
                symbol=symbol,
                side=side,
                quantity=order.quantity
            )
        else:
            if not order.price:
                raise HTTPException(status_code=400, detail="限价单需要指定价格")
            result = binance.place_limit_order(
                symbol=symbol,
                side=side,
                quantity=order.quantity,
                price=order.price
            )
        
        # 保存订单记录
        db_order = models.Order(
            account_id=order.account_id,
            order_id=str(result.get("order_id")),
            symbol=order.symbol,
            side=order.side,
            order_type=order.order_type,
            quantity=order.quantity,
            price=order.price,
            status=result.get("status", "pending").lower(),
            filled_quantity=result.get("filled_quantity", 0),
            filled_price=result.get("price"),
            strategy_id=order.strategy_id
        )
        db.add(db_order)
        db.commit()
        db.refresh(db_order)
        
        return db_order
        
    except Exception as e:
        logger.error(f"下单失败: {e}")
        raise HTTPException(status_code=500, detail=f"下单失败: {str(e)}")


@router.get("/orders", response_model=List[schemas.Order])
def get_orders(account_id: int = None, skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    """获取订单列表"""
    query = db.query(models.Order)
    if account_id:
        query = query.filter(models.Order.account_id == account_id)
    orders = query.offset(skip).limit(limit).all()
    return orders


@router.get("/orders/{order_id}", response_model=schemas.Order)
def get_order(order_id: int, db: Session = Depends(get_db)):
    """获取订单详情"""
    order = db.query(models.Order).filter(models.Order.id == order_id).first()
    if not order:
        raise HTTPException(status_code=404, detail="订单不存在")
    return order


@router.get("/positions", response_model=List[schemas.Position])
def get_positions(account_id: int, db: Session = Depends(get_db)):
    """获取持仓列表"""
    positions = db.query(models.Position).filter(
        models.Position.account_id == account_id
    ).all()
    return positions


@router.get("/accounts/{account_id}/balance")
def get_account_balance(account_id: int, db: Session = Depends(get_db)):
    """获取账户余额"""
    account = db.query(models.Account).filter(models.Account.id == account_id).first()
    if not account:
        raise HTTPException(status_code=404, detail="账户不存在")
    
    if not account.api_key or not account.api_secret:
        raise HTTPException(status_code=400, detail="账户API密钥未配置")
    
    try:
        binance = BinanceService(
            api_key=account.api_key,
            api_secret=account.api_secret,
            testnet=True
        )
        balance = binance.get_balance("USDT")
        
        # 更新账户余额
        account.balance = balance
        db.commit()
        
        return {
            "account_id": account_id,
            "balance": balance,
            "currency": "USDT"
        }
    except Exception as e:
        logger.error(f"获取余额失败: {e}")
        raise HTTPException(status_code=500, detail=f"获取余额失败: {str(e)}")

