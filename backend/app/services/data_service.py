"""
数据获取服务
支持多种免费数据源：akshare, yfinance
"""
import pandas as pd
import akshare as ak
import yfinance as yf
from datetime import datetime, timedelta
from typing import Optional, List
import logging

logger = logging.getLogger(__name__)


class DataService:
    """数据获取服务"""
    
    @staticmethod
    def get_crypto_data(symbol: str, timeframe: str = "1d", 
                       start_date: Optional[datetime] = None,
                       end_date: Optional[datetime] = None,
                       limit: int = 100) -> pd.DataFrame:
        """
        获取加密货币数据（使用yfinance）
        
        Args:
            symbol: 交易对，如 'BTC-USD', 'ETH-USD'
            timeframe: 时间周期 '1m', '5m', '15m', '1h', '1d'
            start_date: 开始日期
            end_date: 结束日期
            limit: 数据条数限制
        """
        try:
            # 转换时间周期格式
            interval_map = {
                "1m": "1m", "5m": "5m", "15m": "15m",
                "1h": "1h", "4h": "4h", "1d": "1d"
            }
            interval = interval_map.get(timeframe, "1d")
            
            # 如果没有指定日期，使用默认值
            if not end_date:
                end_date = datetime.now()
            if not start_date:
                if timeframe == "1d":
                    start_date = end_date - timedelta(days=limit)
                else:
                    start_date = end_date - timedelta(days=7)
            
            # 获取数据
            ticker = yf.Ticker(symbol)
            df = ticker.history(
                start=start_date,
                end=end_date,
                interval=interval
            )
            
            if df.empty:
                logger.warning(f"未获取到数据: {symbol}")
                return pd.DataFrame()
            
            # 重命名列以匹配标准格式
            df = df.reset_index()
            df.columns = ['datetime', 'open', 'high', 'low', 'close', 'volume']
            df['datetime'] = pd.to_datetime(df['datetime'])
            
            # 限制数据量
            if len(df) > limit:
                df = df.tail(limit)
            
            return df
            
        except Exception as e:
            logger.error(f"获取加密货币数据失败: {e}")
            return pd.DataFrame()
    
    @staticmethod
    def get_stock_data(symbol: str, timeframe: str = "1d",
                      start_date: Optional[datetime] = None,
                      end_date: Optional[datetime] = None) -> pd.DataFrame:
        """
        获取A股数据（使用akshare）
        
        Args:
            symbol: 股票代码，如 '000001', '600000'
            timeframe: 时间周期 '1d', '1w', '1m'
            start_date: 开始日期
            end_date: 结束日期
        """
        try:
            # 转换时间周期
            period_map = {
                "1d": "daily",
                "1w": "weekly",
                "1m": "monthly"
            }
            period = period_map.get(timeframe, "daily")
            
            # 获取数据
            df = ak.stock_zh_a_hist(
                symbol=symbol,
                period=period,
                start_date=start_date.strftime("%Y%m%d") if start_date else None,
                end_date=end_date.strftime("%Y%m%d") if end_date else None,
                adjust="qfq"  # 前复权
            )
            
            if df.empty:
                logger.warning(f"未获取到股票数据: {symbol}")
                return pd.DataFrame()
            
            # 重命名列
            df.columns = ['date', 'open', 'close', 'high', 'low', 'volume', 'turnover', 'amplitude', 'change_pct', 'change_amount', 'turnover_rate']
            df = df[['date', 'open', 'high', 'low', 'close', 'volume']]
            df['date'] = pd.to_datetime(df['date'])
            df.rename(columns={'date': 'datetime'}, inplace=True)
            
            return df
            
        except Exception as e:
            logger.error(f"获取股票数据失败: {e}")
            return pd.DataFrame()
    
    @staticmethod
    def get_data(symbol: str, data_type: str = "crypto",
                timeframe: str = "1d",
                start_date: Optional[datetime] = None,
                end_date: Optional[datetime] = None,
                limit: int = 100) -> pd.DataFrame:
        """
        统一数据获取接口
        
        Args:
            symbol: 交易标的
            data_type: 数据类型 'crypto' 或 'stock'
            timeframe: 时间周期
            start_date: 开始日期
            end_date: 结束日期
            limit: 数据条数限制
        """
        if data_type == "crypto":
            return DataService.get_crypto_data(
                symbol, timeframe, start_date, end_date, limit
            )
        elif data_type == "stock":
            return DataService.get_stock_data(
                symbol, timeframe, start_date, end_date
            )
        else:
            logger.error(f"不支持的数据类型: {data_type}")
            return pd.DataFrame()

