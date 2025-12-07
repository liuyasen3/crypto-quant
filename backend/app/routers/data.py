"""
数据管理路由
"""
from fastapi import APIRouter, HTTPException
from typing import Optional
from datetime import datetime
from app.schemas import MarketDataRequest, MarketData
from app.services.data_service import DataService
import pandas as pd

router = APIRouter()


@router.post("/fetch", response_model=list)
def fetch_market_data(request: MarketDataRequest):
    """
    获取市场数据
    
    支持的数据类型:
    - crypto: 加密货币 (使用yfinance)
    - stock: A股 (使用akshare)
    """
    try:
        # 默认使用加密货币数据
        data_type = "crypto"
        
        # 获取数据
        df = DataService.get_data(
            symbol=request.symbol,
            data_type=data_type,
            timeframe=request.timeframe,
            start_date=request.start_date,
            end_date=request.end_date,
            limit=request.limit
        )
        
        if df.empty:
            raise HTTPException(status_code=404, detail="未获取到数据")
        
        # 转换为字典列表
        result = []
        for _, row in df.iterrows():
            result.append({
                "symbol": request.symbol,
                "timeframe": request.timeframe,
                "open_time": row['datetime'].isoformat() if 'datetime' in row else None,
                "open_price": float(row['open']),
                "high_price": float(row['high']),
                "low_price": float(row['low']),
                "close_price": float(row['close']),
                "volume": float(row['volume'])
            })
        
        return result
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"获取数据失败: {str(e)}")


@router.get("/symbols")
def get_available_symbols():
    """获取可用的交易对列表"""
    # 常见的加密货币交易对
    crypto_symbols = [
        "BTC-USD", "ETH-USD", "BNB-USD", "SOL-USD",
        "ADA-USD", "XRP-USD", "DOT-USD", "DOGE-USD"
    ]
    
    return {
        "crypto": crypto_symbols,
        "stock": ["000001", "600000", "000002"]  # 示例股票代码
    }

