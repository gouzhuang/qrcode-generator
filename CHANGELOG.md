# Changelog

本文档记录 qrcode-generator 项目的所有重要变更。

格式基于 [Keep a Changelog](https://keepachangelog.com/zh-CN/1.0.0/)，
版本号遵循 [语义化版本](https://semver.org/lang/zh-CN/)。

## [0.2.0]

### Added
- 新增可配置的 Logo 参数：
  - `--logo-size-ratio`: 控制 Logo 占二维码尺寸的比例（默认 0.2）
  - `--logo-bg-ratio`: 控制 Logo 背景尺寸系数（默认 1.2）
  - `--corner-radius-ratio`: 控制圆角半径占边长的比例（默认 0.15）
- 添加 `-v/--version` 命令行参数，显示当前版本号
- 实现动态版本号管理，使用 `importlib.metadata` 从已安装的包中读取版本号
- 添加 pytest 测试框架和开发依赖
- 创建完整的单元测试覆盖，包含 11 个测试用例（新增 3 个版本号相关测试）
- 添加项目元数据：
  - 作者信息：Gou Zhuang (gouzhuang@gmail.com)
  - 许可证：MIT
  - 项目主页和仓库链接
- 添加代码注释说明核心逻辑：
  - QRCode version 参数说明
  - 图像重采样质量说明
  - Logo 尺寸计算说明
- 创建 `VERSION_MANAGEMENT.md` 文档，详细介绍版本号管理的最佳实践和不同方案对比

### Changed
- 重构 `embed_logo` 函数签名，移除未使用的 `box_size` 参数
- 重命名 `generate_qrcode` 函数中的变量：`version` → `error_correction`，提高代码可读性
- 更新 `README.md` 文档，添加新的 CLI 参数说明

### Fixed
- 修复 `pyproject.toml` 中的构建配置错误：
  - 将 `packages = ["gen_qrcode.py"]` 修正为 `py-modules = ["gen_qrcode"]`
  - 添加 `only-include` 配置以正确识别单文件项目
- 修复导入语句位置问题：将 `ImageDraw` 导入从函数内部移到文件顶部
- 修复代码中的魔术值，提取为可配置常量（`LOGO_SIZE_RATIO`、`LOGO_BG_RATIO`、`CORNER_RADIUS_RATIO`）

### Improved
- 优化项目结构和配置，符合 Python 打包最佳实践
- 提升代码可维护性和可配置性

## [0.1.0] - 2024-12-24

### Added
- 初始版本发布
- 支持生成 Website URL 二维码
- 支持在二维码中心嵌入 Logo，带白色圆角方形底衬
- 支持四种预设分辨率：small (256px)、medium (512px)、large (1024px)、xlarge (2048px)
- 支持自定义像素尺寸（最小 64px）
- 输出格式为 PNG
- 使用 uv 进行依赖管理
- 命令行工具入口点：`gen-qrcode`

---

**[Unreleased]** 表示当前开发版本中的变更，尚未正式发布。
