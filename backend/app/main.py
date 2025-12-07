"""
量化交易系统 - FastAPI主应用
"""
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.database import engine, Base
from app.routers import strategies, backtest, trading, data, accounts

# 创建数据库表
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="量化交易系统",
    description="低成本量化交易系统MVP版本",
    version="1.0.0"
)

# 配置CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # 生产环境应限制具体域名
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# 注册路由
app.include_router(accounts.router, prefix="/api/accounts", tags=["账户管理"])
app.include_router(data.router, prefix="/api/data", tags=["数据管理"])
app.include_router(strategies.router, prefix="/api/strategies", tags=["策略管理"])
app.include_router(backtest.router, prefix="/api/backtest", tags=["回测"])
app.include_router(trading.router, prefix="/api/trading", tags=["交易"])


@app.get("/")
async def root():
    return {
        "message": "量化交易系统API",
        "version": "1.0.0",
        "status": "running"
    }


@app.get("/api/health")
async def health_check():
    return {"status": "healthy"}

