#!/usr/bin/env python3
"""
增强《文心雕龙今译》PDF文件的清晰度
"""

from main import batch_enhance

# 输入和输出目录
input_dir = "C:\\Users\\zjunc\\Desktop\\mybooks2"
output_dir = "C:\\Users\\zjunc\\Desktop\\mybooks2_enhanced"

# 增强参数
language = "chi_sim"  # 中文
enhance_level = "high"  # 高增强级别
dpi = 300  # 分辨率

print("="*60)
print("增强《文心雕龙今译》PDF文件")
print("="*60)
print(f"输入目录: {input_dir}")
print(f"输出目录: {output_dir}")
print(f"语言: {language}")
print(f"增强级别: {enhance_level}")
print(f"DPI: {dpi}")
print("-"*60)

# 执行批量增强
results = batch_enhance(
    input_dir,
    output_dir,
    language=language,
    dpi=dpi,
    enhance_level=enhance_level
)

print("\n处理结果:")
print("="*60)
for result in results:
    if 'error' in result:
        print(f"文件: {result['input_file']} - 失败: {result['error']}")
    else:
        print(f"文件: {result['input_file']}")
        print(f"  识别准确率: {result['accuracy']:.2f}%")
        print(f"  处理时间: {result['time']:.2f}秒")
        print(f"  输出文件: {result['output_file']}")
print("="*60)
print("处理完成！")
