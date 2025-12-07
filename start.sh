#!/bin/bash

echo "启动量化交易系统..."
echo ""

echo "启动后端服务..."
cd backend
python run.py &
BACKEND_PID=$!
cd ..

sleep 3

echo "启动前端服务..."
cd frontend
npm run dev &
FRONTEND_PID=$!
cd ..

echo ""
echo "系统启动完成！"
echo "后端: http://localhost:8000"
echo "前端: http://localhost:3000"
echo ""
echo "按 Ctrl+C 停止服务"

# 等待用户中断
wait

