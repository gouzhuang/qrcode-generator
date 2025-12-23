#!/usr/bin/env python3
"""二维码生成命令行工具

支持生成Website URL二维码，可嵌入Logo，支持多种分辨率。
"""

import argparse
import sys
from pathlib import Path

import qrcode
from PIL import Image


# 预设分辨率
RESOLUTIONS = {
    "small": 256,
    "medium": 512,
    "large": 1024,
    "xlarge": 2048,
}


def embed_logo(qr_img: Image.Image, logo_path: str, box_size: int) -> Image.Image:
    """在二维码中心嵌入Logo

    Args:
        qr_img: 二维码图像
        logo_path: Logo文件路径
        box_size: 二维码每个模块的像素大小

    Returns:
        嵌入Logo后的二维码图像
    """
    logo = Image.open(logo_path)

    # 计算Logo大小（约为二维码的1/5）
    qr_width, qr_height = qr_img.size
    logo_size = min(qr_width, qr_height) // 5

    # 调整Logo大小，保持宽高比
    logo_width, logo_height = logo.size
    if logo_width > logo_height:
        new_width = logo_size
        new_height = int(logo_size * logo_height / logo_width)
    else:
        new_height = logo_size
        new_width = int(logo_size * logo_width / logo_height)

    logo = logo.resize((new_width, new_height), Image.Resampling.LANCZOS)

    # 如果Logo有透明通道，转换为RGBA
    if logo.mode != "RGBA":
        logo = logo.convert("RGBA")

    # 计算Logo位置（居中）
    logo_pos = (
        (qr_width - new_width) // 2,
        (qr_height - new_height) // 2,
    )

    # 创建白色背景作为Logo底衬
    bg_size = int(new_width * 1.2)
    bg_pos = (
        (qr_width - bg_size) // 2,
        (qr_height - bg_size) // 2,
    )

    # 在二维码上绘制白色圆角方形背景
    from PIL import ImageDraw
    draw = ImageDraw.Draw(qr_img)
    # 圆角半径为边长的15%
    corner_radius = int(bg_size * 0.15)
    draw.rounded_rectangle(
        [
            bg_pos[0],
            bg_pos[1],
            bg_pos[0] + bg_size,
            bg_pos[1] + bg_size,
        ],
        radius=corner_radius,
        fill="white",
    )

    # 粘贴Logo
    qr_img.paste(logo, logo_pos, logo)

    return qr_img


def generate_qrcode(
    url: str,
    output: str,
    size: int,
    logo_path: str | None = None,
) -> None:
    """生成二维码

    Args:
        url: 要编码的URL
        output: 输出文件路径
        size: 二维码尺寸（像素）
        logo_path: Logo文件路径（可选）
    """
    # 计算box_size（二维码模块数量固定为21-33，这里使用自适应）
    version = qrcode.constants.ERROR_CORRECT_H
    qr = qrcode.QRCode(
        version=1,
        error_correction=version,
        box_size=size // 25,  # 留一些余量
        border=4,
    )

    qr.add_data(url)
    qr.make(fit=True)

    # 生成二维码图像
    qr_img = qr.make_image(fill_color="black", back_color="white")
    qr_img = qr_img.convert("RGB")

    # 调整到指定尺寸
    qr_img = qr_img.resize((size, size), Image.Resampling.LANCZOS)

    # 如果有Logo，嵌入Logo
    if logo_path:
        if not Path(logo_path).exists():
            print(f"错误: Logo文件不存在: {logo_path}", file=sys.stderr)
            sys.exit(1)
        qr_img = embed_logo(qr_img, logo_path, size // 25)

    # 保存图像
    output_path = Path(output)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    qr_img.save(output_path, "PNG")
    print(f"二维码已生成: {output_path}")


def parse_size(size_arg: str) -> int:
    """解析尺寸参数

    支持预设名称或直接指定像素值。
    """
    if size_arg.lower() in RESOLUTIONS:
        return RESOLUTIONS[size_arg.lower()]
    try:
        size = int(size_arg)
        if size < 64:
            print("错误: 尺寸必须至少为64像素", file=sys.stderr)
            sys.exit(1)
        return size
    except ValueError:
        print(
            f"错误: 无效的尺寸 '{size_arg}'，"
            f"可用预设: {', '.join(RESOLUTIONS.keys())}",
            file=sys.stderr,
        )
        sys.exit(1)


def main() -> None:
    parser = argparse.ArgumentParser(
        description="生成二维码命令行工具",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
示例:
  %(prog)s -u https://example.com -o qrcode.png
  %(prog)s -u https://example.com -o qrcode.png -s medium
  %(prog)s -u https://example.com -o qrcode.png -s 2048 --logo logo.png
        """,
    )

    parser.add_argument(
        "-u", "--url",
        required=True,
        help="要生成二维码的URL",
    )

    parser.add_argument(
        "-o", "--output",
        default="qrcode.png",
        help="输出PNG文件路径 (默认: qrcode.png)",
    )

    parser.add_argument(
        "-s", "--size",
        default="large",
        help=f"二维码尺寸。预设: {', '.join(RESOLUTIONS.keys())} 或直接指定像素值 (默认: large, 即1024px)",
    )

    parser.add_argument(
        "-l", "--logo",
        help="Logo文件路径 (PNG/JPG等支持透明度的格式)",
    )

    args = parser.parse_args()

    size = parse_size(args.size)
    generate_qrcode(args.url, args.output, size, args.logo)


if __name__ == "__main__":
    main()
