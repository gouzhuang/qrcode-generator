# 二维码生成器

一个简单易用的命令行二维码生成工具，支持生成 Website URL 二维码、嵌入 Logo、多种分辨率预设。

## 功能特性

- 支持 Website URL 二维码生成
- 支持在二维码中心嵌入 Logo
- 四种预设分辨率：small (256px)、medium (512px)、large (1024px)、xlarge (2048px)
- 支持自定义像素尺寸
- 输出格式为 PNG
- 使用 uv 进行依赖管理

## 安装

### 前置要求

- Python 3.12+
- [uv](https://github.com/astral-sh/uv) 包管理器

### 安装方式

#### 方式一：直接运行（无需安装）

适合临时使用或测试，无需安装到系统。

```bash
cd qrcode-generator
uv run gen_qrcode.py -u https://example.com -o qrcode.png
```

#### 方式二：可编辑模式安装（推荐用于开发）

以开发模式安装到用户环境，代码修改会立即生效。

```bash
cd qrcode-generator
uv pip install -e .
```

安装后可在任何目录直接使用：

```bash
gen-qrcode -u https://example.com -o qrcode.png
```

#### 方式三：正常安装

将工具安装到用户环境，适合日常使用。

```bash
cd qrcode-generator
uv pip install .
```

#### 方式四：使用 uvx 运行（无需克隆）

直接从 GitHub 或本地目录运行，无需安装。

```bash
# 从本地目录运行
uvx --from qrcode-generator gen-qrcode -u https://example.com -o qrcode.png

# 从 Git 仓库运行（需要先发布到 PyPI）
# uvx --from git+https://github.com/username/qrcode-generator gen-qrcode -u https://example.com
```

### 卸载

```bash
uv pip uninstall qrcode-generator
```

## 使用方法

### 基本用法

```bash
# 安装后直接使用（推荐）
gen-qrcode -u https://example.com -o qrcode.png

# 或使用 uv run（无需安装）
uv run gen_qrcode.py -u https://example.com -o qrcode.png
```

### 命令行参数

| 参数 | 简写 | 必填 | 说明 |
|------|------|------|------|
| `--url` | `-u` | 是 | 要生成二维码的 URL |
| `--output` | `-o` | 否 | 输出 PNG 文件路径（默认：qrcode.png） |
| `--size` | `-s` | 否 | 二维码尺寸，见下文尺寸说明（默认：large） |
| `--logo` | `-l` | 否 | Logo 文件路径（可选） |
| `--logo-size-ratio` | - | 否 | Logo 尺寸占二维码的比例（默认：0.2） |
| `--logo-bg-ratio` | - | 否 | Logo 背景尺寸系数（默认：1.2） |
| `--corner-radius-ratio` | - | 否 | 圆角半径占边长的比例（默认：0.15） |
| `--help` | `-h` | 否 | 显示帮助信息 |

### 尺寸预设

| 预设名称 | 尺寸（像素） |
|----------|--------------|
| `small` | 256 x 256 |
| `medium` | 512 x 512 |
| `large` | 1024 x 1024 |
| `xlarge` | 2048 x 2048 |

也可以直接指定像素值（最小 64px）。

### 使用示例

```bash
# 安装后使用
gen-qrcode -u https://github.com -o github_qr.png -s small
gen-qrcode -u https://github.com -o github_qr.png -s 768
gen-qrcode -u https://example.com -o qrcode.png --logo logo.png
gen-qrcode -u https://example.com -o output/qrcode.png -s xlarge --logo assets/logo.png

# 或使用 uv run（无需安装）
uv run gen_qrcode.py -u https://github.com -o github_qr.png -s small
```

## Logo 说明

- 支持常见图像格式（PNG、JPG 等）
- Logo 会自动缩放至二维码尺寸的约 1/5
- Logo 居中显示，带有白色方形圆角底衬以确保可读性
- 建议使用正方形或接近正方形的 Logo
- 建议使用带透明通道的 PNG 格式以获得最佳效果

## 项目结构

```
qrcode-generator/
├── .venv/           # 虚拟环境
├── gen_qrcode.py    # 主程序
├── pyproject.toml   # 项目配置
└── README.md        # 本文件
```

## 依赖项

- `qrcode` - 二维码生成库
- `pillow` - 图像处理库

## 开发

```bash
# 运行程序
uv run gen_qrcode.py -u https://example.com

# 以可编辑模式安装
uv pip install -e .

# 添加新依赖
uv add <package-name>

# 更新依赖
uv sync
```

## License

MIT
