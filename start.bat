@echo off
echo 启动量化交易系统...
echo.

echo 启动后端服务...
start cmd /k "cd backend && python run.py"

timeout /t 3 /nobreak >nul

echo 启动前端服务...
start cmd /k "cd frontend && npm run dev"

echo.
echo 系统启动完成！
echo 后端: http://localhost:8000
echo 前端: http://localhost:3000
echo.
pause

