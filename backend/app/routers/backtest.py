"""
回测路由
"""
from fastapi import APIRouter, Depends, HTTPException, BackgroundTasks
from sqlalchemy.orm import Session
from typing import List
from datetime import datetime
from app.database import get_db
from app import models, schemas
from app.services.backtest_service import BacktestService
from app.services.data_service import DataService
from app.strategies.ma_strategy import MAStrategy
import json
import logging

router = APIRouter()
logger = logging.getLogger(__name__)


def run_backtest_task(backtest_id: int, db: Session):
    """后台运行回测任务"""
    try:
        backtest = db.query(models.Backtest).filter(models.Backtest.id == backtest_id).first()
        if not backtest:
            return
        
        # 更新状态为运行中
        backtest.status = "running"
        db.commit()
        
        # 获取策略
        strategy = db.query(models.Strategy).filter(models.Strategy.id == backtest.strategy_id).first()
        if not strategy:
            backtest.status = "failed"
            db.commit()
            return
        
        # 获取历史数据
        df = DataService.get_crypto_data(
            symbol=backtest.symbol,
            timeframe="1d",
            start_date=backtest.start_date,
            end_date=backtest.end_date,
            limit=1000
        )
        
        if df.empty:
            backtest.status = "failed"
            db.commit()
            return
        
        # 解析策略参数
        strategy_params = {}
        if strategy.params:
            try:
                strategy_params = json.loads(strategy.params)
            except:
                pass
        
        # 运行回测
        result = BacktestService.run_backtest(
            strategy_class=MAStrategy,
            data=df,
            initial_cash=backtest.initial_capital,
            commission=0.001,
            strategy_params=strategy_params
        )
        
        # 更新回测结果
        backtest.final_value = result.get("final_value")
        backtest.total_return = result.get("total_return")
        backtest.max_drawdown = result.get("max_drawdown")
        backtest.sharpe_ratio = result.get("sharpe_ratio")
        backtest.win_rate = result.get("win_rate")
        backtest.total_trades = result.get("total_trades")
        backtest.result_data = json.dumps(result, ensure_ascii=False)
        backtest.status = "completed"
        backtest.completed_at = datetime.now()
        
        db.commit()
        logger.info(f"回测完成: {backtest_id}")
        
    except Exception as e:
        logger.error(f"回测失败: {e}")
        backtest = db.query(models.Backtest).filter(models.Backtest.id == backtest_id).first()
        if backtest:
            backtest.status = "failed"
            db.commit()


@router.post("/", response_model=schemas.Backtest)
def create_backtest(backtest: schemas.BacktestCreate, background_tasks: BackgroundTasks, db: Session = Depends(get_db)):
    """创建并运行回测"""
    # 创建回测记录
    db_backtest = models.Backtest(**backtest.dict())
    db.add(db_backtest)
    db.commit()
    db.refresh(db_backtest)
    
    # 后台运行回测
    background_tasks.add_task(run_backtest_task, db_backtest.id, db)
    
    return db_backtest


@router.get("/", response_model=List[schemas.Backtest])
def get_backtests(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    """获取回测列表"""
    backtests = db.query(models.Backtest).offset(skip).limit(limit).all()
    return backtests


@router.get("/{backtest_id}", response_model=schemas.Backtest)
def get_backtest(backtest_id: int, db: Session = Depends(get_db)):
    """获取回测详情"""
    backtest = db.query(models.Backtest).filter(models.Backtest.id == backtest_id).first()
    if not backtest:
        raise HTTPException(status_code=404, detail="回测不存在")
    return backtest


@router.get("/{backtest_id}/result")
def get_backtest_result(backtest_id: int, db: Session = Depends(get_db)):
    """获取回测详细结果"""
    backtest = db.query(models.Backtest).filter(models.Backtest.id == backtest_id).first()
    if not backtest:
        raise HTTPException(status_code=404, detail="回测不存在")
    
    if backtest.status != "completed":
        raise HTTPException(status_code=400, detail="回测尚未完成")
    
    if not backtest.result_data:
        raise HTTPException(status_code=404, detail="回测结果数据不存在")
    
    try:
        result = json.loads(backtest.result_data)
        return result
    except:
        raise HTTPException(status_code=500, detail="解析回测结果失败")

