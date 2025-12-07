# 量化交易系统 - 安装和配置指南

## 系统要求

- Python 3.9+
- Node.js 16+
- npm 或 yarn

## 安装步骤

### 1. 后端安装

```bash
# 进入后端目录
cd backend

# 创建虚拟环境（推荐）
python -m venv venv

# 激活虚拟环境
# Windows:
venv\Scripts\activate
# Linux/Mac:
source venv/bin/activate

# 安装Python依赖
pip install -r requirements.txt

# 创建环境变量文件
# Windows:
copy .env.example .env
# Linux/Mac:
cp .env.example .env
```

### 2. 前端安装

```bash
# 进入前端目录
cd frontend

# 安装依赖
npm install
```

## 配置说明

### 后端配置

编辑 `backend/.env` 文件：

```env
# 数据库配置（SQLite，默认即可）
DATABASE_URL=sqlite:///./quant_trading.db

# 币安API配置
BINANCE_TESTNET=true  # 使用测试网，生产环境改为false

# 日志级别
LOG_LEVEL=INFO
```

### 币安API配置

1. **测试网配置（推荐用于开发）**
   - 访问：https://testnet.binance.vision/
   - 注册测试账户
   - 获取API Key和Secret
   - 在系统"账户管理"页面添加账户

2. **正式环境配置（谨慎使用）**
   - 访问：https://www.binance.com/
   - 登录账户
   - 进入API管理页面
   - 创建API Key（注意权限设置）
   - 将 `BINANCE_TESTNET=false` 并配置API密钥

## 启动系统

### 方式一：使用启动脚本

**Windows:**
```bash
start.bat
```

**Linux/Mac:**
```bash
chmod +x start.sh
./start.sh
```

### 方式二：手动启动

**启动后端:**
```bash
cd backend
python run.py
```

**启动前端（新终端）:**
```bash
cd frontend
npm run dev
```

## 访问系统

- 前端界面：http://localhost:3000
- 后端API：http://localhost:8000
- API文档：http://localhost:8000/docs

## 常见问题

### 1. 端口被占用

如果8000或3000端口被占用，可以修改：
- 后端端口：编辑 `backend/run.py` 中的 `port=8000`
- 前端端口：编辑 `frontend/vite.config.js` 中的 `port: 3000`

### 2. 数据库初始化

首次运行会自动创建SQLite数据库文件 `quant_trading.db`

### 3. 依赖安装失败

- Python依赖：确保使用Python 3.9+
- Node依赖：确保使用Node.js 16+

### 4. 币安API连接失败

- 检查网络连接
- 确认API Key和Secret正确
- 测试网和正式网不要混用

## 下一步

1. 配置币安测试账户
2. 创建交易策略
3. 运行回测验证策略
4. 在测试网进行实盘测试

