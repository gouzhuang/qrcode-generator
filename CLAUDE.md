# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## 项目概述

这是一个 Python 命令行二维码生成工具，使用现代 Python 工具链（uv + hatchling）构建。项目采用单文件架构，所有核心功能位于 `gen_qrcode.py`。

## 常用命令

### 运行程序
```bash
# 直接运行（无需安装）
uv run gen_qrcode.py -u https://example.com -o qrcode.png

# 安装后使用（开发模式）
uv pip install -e .
gen-qrcode -u https://example.com -o qrcode.png
```

### 依赖管理
```bash
# 同步依赖
uv sync

# 添加新依赖
uv add <package-name>

# 开发模式安装
uv pip install -e .

# 卸载
uv pip uninstall qrcode-generator
```

## 架构说明

### 核心文件
- **`gen_qrcode.py`**: 唯一的源代码文件，包含所有功能
  - `generate_qrcode()`: 二维码生成主函数
  - `embed_logo()`: Logo 嵌入功能（带白色方形圆角底衬）
  - `parse_size()`: 尺寸参数解析（支持预设和自定义像素值）
  - `main()`: 命令行入口

### 项目配置
- **`pyproject.toml`**: 定义项目元数据、依赖和命令行脚本入口点
  - 入口点: `gen-qrcode = "gen_qrcode:main"`
  - 构建后端: `hatchling`
  - Python 版本要求: `>=3.12`

### 尺寸预设
```python
RESOLUTIONS = {
    "small": 256,
    "medium": 512,
    "large": 1024,
    "xlarge": 2048,
}
```

### Logo 嵌入机制
Logo 会自动缩放至二维码尺寸的约 1/5，居中放置，并带有 1.2 倍于 Logo 尺寸的白色圆形底衬以确保可读性。

## 依赖项
- `qrcode[pil] >= 8.2`: 二维码生成
- `pillow >= 12.0.0`: 图像处理
