"""
将流马第一帧图片转换为ICO图标文件
"""
import sys
import os
from pathlib import Path

try:
    from PIL import Image
except ImportError:
    print("错误: 需要安装 Pillow 库")
    print("请运行: pip install Pillow")
    sys.exit(1)

def create_icon():
    """创建ICO图标文件"""
    # 找到流马第一帧图片
    icon_source = Path("src/assets/白马造型/站定/站定_frame_0001.png")
    
    if not icon_source.exists():
        print(f"错误: 未找到图标源文件: {icon_source}")
        return False
    
    # 输出ICO文件路径
    icon_output = Path("app_icon.ico")
    
    try:
        # 打开PNG图片
        img = Image.open(icon_source)
        
        # 创建多个尺寸的图标（Windows需要）
        sizes = [(16, 16), (32, 32), (48, 48), (64, 64), (128, 128), (256, 256)]
        
        # 生成不同尺寸的图标
        icon_images = []
        for size in sizes:
            resized = img.resize(size, Image.Resampling.LANCZOS)
            icon_images.append(resized)
        
        # 保存为ICO文件（包含多个尺寸）
        # PIL需要将所有尺寸的图片都传入
        icon_images[0].save(
            icon_output,
            format='ICO',
            sizes=[(s.width, s.height) for s in icon_images],
            append_images=icon_images[1:] if len(icon_images) > 1 else []
        )
        
        print(f"✓ 图标文件已创建: {icon_output}")
        print(f"  源文件: {icon_source}")
        return True
        
    except Exception as e:
        print(f"错误: 创建图标失败: {e}")
        import traceback
        traceback.print_exc()
        return False

if __name__ == '__main__':
    print("=" * 50)
    print("创建应用程序图标")
    print("=" * 50)
    print()
    
    if create_icon():
        print()
        print("完成！现在可以运行打包脚本了。")
    else:
        print()
        print("失败！请检查错误信息。")
        sys.exit(1)

