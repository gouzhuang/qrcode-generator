"""测试 gen_qrcode 模块"""

import pytest
from gen_qrcode import parse_size, RESOLUTIONS, LOGO_SIZE_RATIO, LOGO_BG_RATIO, CORNER_RADIUS_RATIO, get_version, VERSION


class TestParseSize:
    """测试尺寸解析功能"""

    def test_parse_size_presets_lowercase(self):
        """测试小写预设名称"""
        assert parse_size("small") == 256
        assert parse_size("medium") == 512
        assert parse_size("large") == 1024
        assert parse_size("xlarge") == 2048

    def test_parse_size_presets_uppercase(self):
        """测试大写预设名称"""
        assert parse_size("SMALL") == 256
        assert parse_size("MEDIUM") == 512

    def test_parse_size_custom_values(self):
        """测试自定义像素值"""
        assert parse_size("128") == 128
        assert parse_size("512") == 512
        assert parse_size("768") == 768
        assert parse_size("4096") == 4096

    def test_parse_size_minimum_boundary(self):
        """测试最小边界值"""
        assert parse_size("64") == 64

    def test_parse_size_invalid_string(self, capsys):
        """测试无效字符串"""
        with pytest.raises(SystemExit):
            parse_size("invalid")
        captured = capsys.readouterr()
        assert "无效的尺寸" in captured.err

    def test_parse_size_too_small(self, capsys):
        """测试过小尺寸"""
        with pytest.raises(SystemExit):
            parse_size("63")
        captured = capsys.readouterr()
        assert "至少为64像素" in captured.err


class TestConstants:
    """测试常量定义"""

    def test_resolutions_dict(self):
        """测试分辨率字典"""
        assert isinstance(RESOLUTIONS, dict)
        assert len(RESOLUTIONS) == 4
        assert "small" in RESOLUTIONS
        assert "medium" in RESOLUTIONS
        assert "large" in RESOLUTIONS
        assert "xlarge" in RESOLUTIONS

    def test_logo_config_ratios(self):
        """测试 Logo 配置常量"""
        assert isinstance(LOGO_SIZE_RATIO, float)
        assert LOGO_SIZE_RATIO == 0.2
        assert isinstance(LOGO_BG_RATIO, float)
        assert LOGO_BG_RATIO == 1.2
        assert isinstance(CORNER_RADIUS_RATIO, float)
        assert CORNER_RADIUS_RATIO == 0.15


class TestVersion:
    """测试版本号功能"""

    def test_get_version_function(self):
        """测试 get_version 函数"""
        version = get_version()
        assert isinstance(version, str)
        assert len(version) > 0

    def test_version_constant(self):
        """测试 VERSION 常量"""
        assert isinstance(VERSION, str)
        assert len(VERSION) > 0
        # 验证 VERSION 是从 get_version() 获取的
        assert VERSION == get_version()

    def test_version_format(self):
        """测试版本号格式"""
        version = get_version()
        # 版本号应符合 semantic versioning 格式（如 0.1.0 或 0.1.0.dev0）
        parts = version.split(".")
        assert len(parts) >= 2  # 至少包含主版本和次版本
        # 主版本号应为数字
        assert parts[0].isdigit()
        # 次版本号应为数字或包含 dev 等标识
        assert parts[1].isdigit() or "dev" in version.lower()
