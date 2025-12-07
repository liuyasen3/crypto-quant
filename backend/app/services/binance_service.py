"""
币安交易服务
"""
from binance.client import Client
from binance.exceptions import BinanceAPIException
from typing import Optional, Dict, List
import logging

logger = logging.getLogger(__name__)


class BinanceService:
    """币安交易服务"""
    
    def __init__(self, api_key: str, api_secret: str, testnet: bool = True):
        """
        初始化币安客户端
        
        Args:
            api_key: API密钥
            api_secret: API密钥
            testnet: 是否使用测试网
        """
        self.api_key = api_key
        self.api_secret = api_secret
        self.testnet = testnet
        
        if testnet:
            # 使用测试网
            self.client = Client(
                api_key=api_key,
                api_secret=api_secret,
                testnet=True
            )
        else:
            # 使用正式环境
            self.client = Client(
                api_key=api_key,
                api_secret=api_secret
            )
    
    def get_account_info(self) -> Dict:
        """获取账户信息"""
        try:
            account = self.client.get_account()
            return {
                "balance": float(account.get("totalWalletBalance", 0)),
                "available_balance": float(account.get("availableBalance", 0)),
                "positions": account.get("positions", [])
            }
        except BinanceAPIException as e:
            logger.error(f"获取账户信息失败: {e}")
            raise
    
    def get_balance(self, asset: str = "USDT") -> float:
        """获取指定资产余额"""
        try:
            balance = self.client.get_asset_balance(asset=asset)
            return float(balance.get("free", 0))
        except BinanceAPIException as e:
            logger.error(f"获取余额失败: {e}")
            return 0.0
    
    def place_market_order(self, symbol: str, side: str, quantity: float) -> Dict:
        """
        下市价单
        
        Args:
            symbol: 交易对，如 'BTCUSDT'
            side: 方向 'BUY' 或 'SELL'
            quantity: 数量
        """
        try:
            order = self.client.create_order(
                symbol=symbol,
                side=side,
                type=Client.ORDER_TYPE_MARKET,
                quantity=quantity
            )
            return {
                "order_id": order.get("orderId"),
                "symbol": order.get("symbol"),
                "side": order.get("side"),
                "status": order.get("status"),
                "filled_quantity": float(order.get("executedQty", 0)),
                "price": float(order.get("price", 0))
            }
        except BinanceAPIException as e:
            logger.error(f"下单失败: {e}")
            raise
    
    def place_limit_order(self, symbol: str, side: str, quantity: float, price: float) -> Dict:
        """
        下限价单
        
        Args:
            symbol: 交易对
            side: 方向 'BUY' 或 'SELL'
            quantity: 数量
            price: 价格
        """
        try:
            order = self.client.create_order(
                symbol=symbol,
                side=side,
                type=Client.ORDER_TYPE_LIMIT,
                timeInForce=Client.TIME_IN_FORCE_GTC,
                quantity=quantity,
                price=price
            )
            return {
                "order_id": order.get("orderId"),
                "symbol": order.get("symbol"),
                "side": order.get("side"),
                "status": order.get("status"),
                "quantity": float(order.get("origQty", 0)),
                "price": float(order.get("price", 0))
            }
        except BinanceAPIException as e:
            logger.error(f"下限价单失败: {e}")
            raise
    
    def cancel_order(self, symbol: str, order_id: int) -> Dict:
        """取消订单"""
        try:
            result = self.client.cancel_order(symbol=symbol, orderId=order_id)
            return {
                "order_id": result.get("orderId"),
                "status": "CANCELLED"
            }
        except BinanceAPIException as e:
            logger.error(f"取消订单失败: {e}")
            raise
    
    def get_order_status(self, symbol: str, order_id: int) -> Dict:
        """查询订单状态"""
        try:
            order = self.client.get_order(symbol=symbol, orderId=order_id)
            return {
                "order_id": order.get("orderId"),
                "symbol": order.get("symbol"),
                "side": order.get("side"),
                "status": order.get("status"),
                "quantity": float(order.get("origQty", 0)),
                "filled_quantity": float(order.get("executedQty", 0)),
                "price": float(order.get("price", 0))
            }
        except BinanceAPIException as e:
            logger.error(f"查询订单状态失败: {e}")
            raise
    
    def get_open_orders(self, symbol: Optional[str] = None) -> List[Dict]:
        """获取未成交订单"""
        try:
            if symbol:
                orders = self.client.get_open_orders(symbol=symbol)
            else:
                orders = self.client.get_open_orders()
            return orders
        except BinanceAPIException as e:
            logger.error(f"获取未成交订单失败: {e}")
            return []
    
    def get_ticker_price(self, symbol: str) -> float:
        """获取当前价格"""
        try:
            ticker = self.client.get_symbol_ticker(symbol=symbol)
            return float(ticker.get("price", 0))
        except BinanceAPIException as e:
            logger.error(f"获取价格失败: {e}")
            return 0.0

