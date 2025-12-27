# Spotlight for Windows

A macOS Spotlight-like search tool for Windows, featuring a minimalist Apple Design UI, powerful file search, and productivity tools.

## ✨ Features

- **Apple Design UI**: Blur effects, rounded corners, drop shadows, and smooth fade/slide animations.
- **Global Hotkey**: Press `Shift + Ctrl + Space` to toggle anywhere.
- **Search Modes**:
  - `Ctrl + 1`: **Apps** (Default) - Quickly launch applications.
  - `Ctrl + 2`: **All Files** - Search your entire user directory.
  - `Ctrl + 3`: **Quick Folders** - Search Desktop, Downloads, Documents, etc.
  - `Ctrl + 4`: **Clipboard History** - Search and paste from up to 60 history items.
- **Quick Look**: Press `Alt` to preview images and text files instantly.
- **Extensions**:
  - **Calculator**: Direct math support (e.g., `(12+5)*4`).
  - **System Commands**: `lock`, `sleep`, `restart`, `shutdown`, `empty` (trash), `settings`.
  - **Web Fallback**: Search Google when no local results are found.
- **Context Menu**: Right-click for "Run as Administrator", "Open File Location", etc.

## 🛠️ Installation & Run

1. **Prerequisites**: Python 3.10+
2. **Install Dependencies**:
   ```bash
   pip install -r requirements.txt
   ```
3. **Run**:
   ```bash
   python main.py
   ```

## 📦 Build Executable

You can build a standalone `.exe` using PyInstaller:

```bash
pyinstaller Spotlight.spec
```
The output will be in the `dist/` folder.

## 📝 License

MIT License

---

# 中文说明

一个仿 macOS Spotlight 聚焦搜索的 Windows 工具。

## ✨ 功能特性

- **Apple 设计风格**: 极简设计，拥有丝滑的进出场动画和毛玻璃效果。
- **全局热键**: `Shift + Ctrl + Space` 随时呼出。
- **多种搜索模式**:
  - `Ctrl + 1`: **应用** (默认) - 快速启动程序。
  - `Ctrl + 2`: **全盘文件** - 搜索用户目录下的所有文件。
  - `Ctrl + 3`: **常用目录** - 仅搜索桌面、下载、文档等。
  - `Ctrl + 4`: **剪贴板历史** - 记录并搜索最近 60 条剪贴板内容。
- **Quick Look 预览**: 选中文件按 `Alt` 键，即可像 macOS 一样快速预览图片或文本。
- **扩展功能**:
  - **计算器**: 直接输入算式（如 `1+1`）并复制结果。
  - **系统命令**: 支持 `lock` (锁屏), `sleep` (睡眠), `empty` (清空回收站) 等。
- **右键菜单**: 支持以管理员运行、打开文件位置、复制路径等。

## 🛠️ 安装与运行

1. 确保安装了 Python 3.10+。
2. 安装依赖库:
   ```bash
   pip install -r requirements.txt
   ```
3. 运行程序:
   ```bash
   python main.py
   ```

## 📦 打包构建

使用 PyInstaller 打包为 exe 文件:

```bash
pyinstaller Spotlight.spec
```
构建完成后，程序将位于 `dist/` 目录下。

