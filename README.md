# QR Code Assistant - 二维码扫描助手

一个简洁的桌面二维码扫描工具，自动识别屏幕上的二维码并安全打开链接。

## ✨ 功能

- 📸 屏幕截图识别二维码
- 🔒 自动检测链接安全性
- 🌐 支持多个二维码选择
- 💻 离线可用，操作简单

## 🚀 快速开始

### 1. 一键安装环境

```bash
python init.py
```

此脚本会自动创建虚拟环境、激活并安装所需依赖。注意：在安装了python环境下直接命令行运行即可。

### 2. 运行程序

环境安装完成后，直接运行：

```bash
python QR.py
```

### 3. 打包为 exe（可选）

```bash
pyinstaller --onedir --windowed --name="QR Code Assistant" --icon=icon.png --hidden-import=PIL --hidden-import=pyzbar.pyzbar --collect-binaries=pyzbar --add-data "icon.png;." QR.py
```

生成的可执行文件在 `dist/QR Code Assistant/` 目录中。

## 📖 使用说明

1. 运行程序
2. 将二维码显示在屏幕上
3. 点击"扫描二维码"按钮
4. 选择要打开的链接（如有多个）

## 🛠️ 技术栈

- Python 3.13
- Pillow（图像处理）
- pyzbar（二维码解码）
- Tkinter（图形界面）

---

**简单、安全、高效的二维码扫描工具** 🎉
