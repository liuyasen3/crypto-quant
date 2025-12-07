# Python 和 Node.js 安装指南

## 方式一：使用 winget 安装（推荐）

### 安装 Python 3.11
```powershell
winget install Python.Python.3.11
```

### 安装 Node.js LTS
```powershell
winget install OpenJS.NodeJS.LTS
```

**注意：** 安装完成后，需要**重新打开命令提示符或 PowerShell** 窗口，环境变量才会生效。

## 方式二：手动下载安装

### 1. 安装 Python

1. 访问 Python 官网：https://www.python.org/downloads/
2. 下载 Python 3.9 或更高版本（推荐 3.11）
3. 运行安装程序
4. **重要：** 勾选 "Add Python to PATH" 选项
5. 点击 "Install Now" 完成安装

### 2. 安装 Node.js

1. 访问 Node.js 官网：https://nodejs.org/
2. 下载 LTS（长期支持）版本（推荐）
3. 运行安装程序
4. 按照默认设置完成安装（会自动添加到 PATH）

## 验证安装

安装完成后，**重新打开**命令提示符或 PowerShell，运行以下命令验证：

```bash
# 检查 Python 版本（应该是 3.9+）
python --version

# 检查 Node.js 版本（应该是 16+）
node --version

# 检查 npm 版本
npm --version
```

如果以上命令都能显示版本号，说明安装成功！

## 安装完成后

安装完成后，请按照 `SETUP.md` 文档继续配置和启动系统。
