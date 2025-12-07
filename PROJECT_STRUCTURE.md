# 项目结构说明文档

## 目录结构

```
lianghua/
├── backend/                          # 后端服务目录
│   ├── app/                          # 应用主目录
│   │   ├── __init__.py              # Python包初始化文件
│   │   ├── main.py                  # FastAPI应用入口文件
│   │   ├── database.py              # 数据库配置和连接管理
│   │   ├── models.py                # SQLAlchemy数据模型定义
│   │   ├── schemas.py               # Pydantic数据验证模式
│   │   ├── routers/                 # API路由模块
│   │   │   ├── __init__.py         # 路由包初始化
│   │   │   ├── accounts.py         # 账户管理API路由
│   │   │   ├── strategies.py       # 策略管理API路由
│   │   │   ├── backtest.py         # 回测功能API路由
│   │   │   ├── trading.py          # 交易功能API路由
│   │   │   └── data.py             # 数据获取API路由
│   │   ├── services/                # 业务逻辑服务层
│   │   │   ├── __init__.py         # 服务包初始化
│   │   │   ├── data_service.py     # 市场数据获取服务
│   │   │   ├── backtest_service.py # 回测引擎服务
│   │   │   └── binance_service.py  # 币安交易接口服务
│   │   └── strategies/              # 交易策略模块
│   │       ├── __init__.py         # 策略包初始化
│   │       └── ma_strategy.py      # 移动平均线策略实现
│   ├── requirements.txt             # Python依赖包列表
│   ├── run.py                       # 后端服务启动脚本
│   ├── .env.example                 # 环境变量配置示例
│   └── .gitignore                   # Git忽略文件配置
│
├── frontend/                        # 前端应用目录
│   ├── src/                         # 源代码目录
│   │   ├── main.js                 # Vue应用入口文件
│   │   ├── App.vue                 # 根组件
│   │   ├── api/                    # API调用封装
│   │   │   └── index.js           # Axios API客户端配置
│   │   ├── router/                 # 路由配置
│   │   │   └── index.js           # Vue Router路由定义
│   │   └── views/                  # 页面组件
│   │       ├── Dashboard.vue      # 仪表盘页面
│   │       ├── Strategies.vue     # 策略管理页面
│   │       ├── Backtest.vue       # 回测管理页面
│   │       ├── Trading.vue        # 交易操作页面
│   │       └── Accounts.vue       # 账户管理页面
│   ├── index.html                  # HTML入口文件
│   ├── package.json                # Node.js依赖和脚本配置
│   └── vite.config.js              # Vite构建工具配置
│
├── README_QUICKSTART.md            # 快速开始指南
├── SETUP.md                        # 安装配置详细说明
├── PROJECT_STRUCTURE.md            # 项目结构说明文档（本文件）
├── readMe.md                       # 项目开发方案文档
├── start.bat                       # Windows启动脚本
└── start.sh                        # Linux/Mac启动脚本
```

## 详细说明

### 后端目录 (backend/)

#### app/ - 应用主目录

**main.py**
- FastAPI应用主入口
- 配置CORS中间件
- 注册所有API路由
- 初始化数据库表结构

**database.py**
- SQLAlchemy数据库引擎配置
- 数据库会话管理
- 支持SQLite数据库（默认）

**models.py**
- 定义所有数据表模型：
  - `Account`: 交易账户模型
  - `Strategy`: 交易策略模型
  - `Backtest`: 回测记录模型
  - `Order`: 交易订单模型
  - `Position`: 持仓信息模型
  - `MarketData`: 市场数据模型

**schemas.py**
- Pydantic数据验证模式
- 定义API请求/响应数据结构
- 数据序列化和反序列化

#### routers/ - API路由模块

**accounts.py**
- `POST /api/accounts` - 创建账户
- `GET /api/accounts` - 获取账户列表
- `GET /api/accounts/{id}` - 获取账户详情
- `PUT /api/accounts/{id}` - 更新账户
- `DELETE /api/accounts/{id}` - 删除账户

**strategies.py**
- `POST /api/strategies` - 创建策略
- `GET /api/strategies` - 获取策略列表
- `GET /api/strategies/{id}` - 获取策略详情
- `PUT /api/strategies/{id}` - 更新策略
- `DELETE /api/strategies/{id}` - 删除策略

**backtest.py**
- `POST /api/backtest` - 创建并运行回测
- `GET /api/backtest` - 获取回测列表
- `GET /api/backtest/{id}` - 获取回测详情
- `GET /api/backtest/{id}/result` - 获取回测详细结果

**trading.py**
- `POST /api/trading/orders` - 创建订单
- `GET /api/trading/orders` - 获取订单列表
- `GET /api/trading/orders/{id}` - 获取订单详情
- `GET /api/trading/positions` - 获取持仓列表
- `GET /api/trading/accounts/{id}/balance` - 获取账户余额

**data.py**
- `POST /api/data/fetch` - 获取市场数据
- `GET /api/data/symbols` - 获取可用交易对列表

#### services/ - 业务逻辑服务层

**data_service.py**
- `get_crypto_data()`: 获取加密货币数据（使用yfinance）
- `get_stock_data()`: 获取A股数据（使用akshare）
- `get_data()`: 统一数据获取接口

**backtest_service.py**
- `run_backtest()`: 运行回测任务
- 集成Backtrader回测引擎
- 计算回测指标（收益率、最大回撤、夏普比率等）

**binance_service.py**
- 币安API封装
- 账户信息查询
- 订单管理（市价单、限价单）
- 持仓查询
- 支持测试网和正式网

#### strategies/ - 交易策略模块

**ma_strategy.py**
- `MAStrategy`: 移动平均线策略类
- 基于Backtrader框架实现
- 金叉死叉交易逻辑
- 可配置短期和长期均线周期

### 前端目录 (frontend/)

#### src/ - 源代码目录

**main.js**
- Vue 3应用入口
- 配置Pinia状态管理
- 配置Vue Router
- 配置Element Plus UI组件库

**App.vue**
- 根组件
- 顶部导航菜单
- 路由视图容器

#### views/ - 页面组件

**Dashboard.vue**
- 系统仪表盘
- 显示统计信息（账户数、策略数、回测数等）
- 系统状态监控

**Strategies.vue**
- 策略管理界面
- 创建、编辑、删除策略
- 策略列表展示

**Backtest.vue**
- 回测管理界面
- 创建回测任务
- 查看回测结果和指标

**Trading.vue**
- 交易操作界面
- 下单功能（买入/卖出）
- 订单列表
- 账户余额查询

**Accounts.vue**
- 账户管理界面
- 添加、编辑、删除账户
- 配置API密钥

#### api/ - API调用封装

**index.js**
- Axios实例配置
- 请求/响应拦截器
- 统一错误处理

#### router/ - 路由配置

**index.js**
- 定义所有前端路由
- 路由与组件映射关系

### 配置文件

**backend/requirements.txt**
- Python依赖包列表
- 包含FastAPI、Backtrader、python-binance等

**frontend/package.json**
- Node.js依赖包列表
- 包含Vue 3、Element Plus、Vite等
- 定义npm脚本命令

**backend/.env.example**
- 环境变量配置示例
- 数据库连接配置
- API密钥配置模板

### 启动脚本

**start.bat** (Windows)
- 同时启动后端和前端服务
- 使用Windows批处理脚本

**start.sh** (Linux/Mac)
- 同时启动后端和前端服务
- 使用Shell脚本

## 数据流

1. **用户操作** → 前端Vue组件
2. **API调用** → Axios发送HTTP请求
3. **路由处理** → FastAPI路由接收请求
4. **业务逻辑** → Service层处理业务
5. **数据访问** → 数据库操作（SQLAlchemy）
6. **外部接口** → 币安API、数据源API
7. **响应返回** → JSON数据返回前端
8. **界面更新** → Vue组件更新显示

## 技术架构

```
┌─────────────────────────────────────┐
│         前端层 (Vue.js)              │
│  - Dashboard / Strategies / Trading │
└──────────────┬──────────────────────┘
               │ HTTP/REST API
┌──────────────▼──────────────────────┐
│       API层 (FastAPI)                │
│  - 路由 / 请求验证 / 响应格式化      │
└──────────────┬──────────────────────┘
               │
┌──────────────▼──────────────────────┐
│      业务逻辑层 (Services)           │
│  - 数据服务 / 回测服务 / 交易服务    │
└──────────────┬──────────────────────┘
               │
┌──────────────▼──────────────────────┐
│      数据层 (SQLite)                 │
│  - 账户 / 策略 / 订单 / 回测记录     │
└─────────────────────────────────────┘
               │
┌──────────────▼──────────────────────┐
│      外部接口层                      │
│  - 币安API / 数据源API               │
└─────────────────────────────────────┘
```

## 扩展指南

### 添加新策略

1. 在 `backend/app/strategies/` 目录创建新策略文件
2. 继承 `bt.Strategy` 类实现策略逻辑
3. 在 `backtest.py` 路由中导入并使用新策略

### 添加新数据源

1. 在 `data_service.py` 中添加新的数据获取方法
2. 在 `data.py` 路由中暴露新的API端点

### 添加新功能模块

1. 在 `routers/` 目录创建新的路由文件
2. 在 `services/` 目录创建对应的服务文件
3. 在 `main.py` 中注册新路由
4. 在前端 `views/` 目录创建对应的页面组件

## 注意事项

1. **数据库文件**: SQLite数据库文件 `quant_trading.db` 会在首次运行时自动创建
2. **环境变量**: 复制 `.env.example` 为 `.env` 并配置实际值
3. **API密钥**: 生产环境请妥善保管API密钥，不要提交到代码仓库
4. **测试网**: 默认使用币安测试网，不会使用真实资金
5. **数据源**: 免费数据源可能有频率限制，注意合理使用

