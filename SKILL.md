# PDF OCR 增强工具

## 技能概述

PDF OCR 增强工具是专门用于解决老旧PDF文字清晰度差问题的智能工具。该工具通过先进的图像处理和OCR技术，能够显著提升低质量PDF文档的文字识别效果，使模糊、低对比度、有噪点的文字变得清晰可辨。

## 功能特性

- **图像处理增强**：自动调整对比度、亮度、去噪，提高文字清晰度
- **OCR文字识别**：使用先进的OCR引擎识别模糊文字
- **多语言支持**：支持中文、英文等多种语言的文字识别
- **批量处理**：支持批量处理多个PDF文件
- **输出格式**：支持输出为可编辑的PDF、Word、TXT等格式
- **质量评估**：自动评估处理前后的文字识别质量

## 技术原理

### 1. 图像处理流程

1. **图像预处理**：
   - 灰度转换
   - 对比度增强
   - 噪声去除
   - 二值化处理
   - 图像锐化

2. **OCR识别**：
   - 使用Tesseract OCR引擎
   - 语言模型选择
   - 文字区域检测
   - 文字识别

3. **后处理**：
   - 文字校对
   - 格式保持
   - 输出格式化

### 2. 核心技术

- **自适应阈值处理**：根据不同区域的光照情况自动调整阈值
- **噪声过滤**：使用中值滤波和高斯滤波去除噪声
- **边缘增强**：使用Sobel算子增强文字边缘
- **上下文识别**：利用语言模型提高识别准确率

## 安装和依赖

### 依赖项
- Python 3.7+
- PyPDF2
- pytesseract
- Pillow (PIL)
- opencv-python
- numpy
- pdf2image
- tesseract-ocr (系统安装)

### 安装步骤
1. 安装系统依赖：
   - Windows: 下载并安装 tesseract-ocr-w64-setup-v5.3.1.20230401.exe
   - macOS: `brew install tesseract`
   - Linux: `apt-get install tesseract-ocr`

2. 安装Python依赖：
   ```bash
   pip install PyPDF2 pytesseract Pillow opencv-python numpy pdf2image
   ```

3. 将本技能目录放置在 `skills` 目录下

## 使用方法

### 基本用法

#### 1. 处理单个PDF文件

```python
from pdf-ocr-enhancer import enhance_pdf

# 基本用法
input_pdf = "old_book.pdf"
output_pdf = "enhanced_book.pdf"

result = enhance_pdf(
    input_pdf,
    output_pdf,
    language="chi_sim+eng",  # 中英文混合
    dpi=300,  # 提高DPI以获得更好的识别效果
    enhance_level="high"  # 增强级别：low, medium, high
)

print(f"处理完成！识别准确率：{result['accuracy']:.2f}%")
print(f"处理时间：{result['time']:.2f}秒")
```

#### 2. 批量处理PDF文件

```python
from pdf-ocr-enhancer import batch_enhance

input_dir = "old_books"
output_dir = "enhanced_books"

results = batch_enhance(
    input_dir,
    output_dir,
    language="chi_sim",
    dpi=300,
    enhance_level="medium"
)

for result in results:
    print(f"文件：{result['input_file']}")
    print(f"识别准确率：{result['accuracy']:.2f}%")
    print(f"输出文件：{result['output_file']}")
    print("-" * 50)
```

#### 3. 调整增强参数

```python
from pdf-ocr-enhancer import enhance_pdf

input_pdf = "old_book.pdf"
output_pdf = "enhanced_book.pdf"

# 自定义增强参数
enhance_params = {
    "contrast": 1.5,  # 对比度增强倍数
    "brightness": 0.2,  # 亮度调整
    "denoise": True,  # 去噪
    "sharpen": True,  # 锐化
    "threshold": "adaptive"  # 自适应阈值
}

result = enhance_pdf(
    input_pdf,
    output_pdf,
    language="chi_sim",
    dpi=400,
    enhance_params=enhance_params
)
```

## 应用场景

### 1. 老旧书籍数字化

- **古籍数字化**：处理扫描的古籍PDF，提高文字识别质量
- **老书重印**：将模糊的老书PDF转换为清晰的可编辑版本
- **学术研究**：处理年代久远的学术文献，提高可读性

### 2. 文档修复

- **受损文档**：修复因扫描质量差导致的模糊文档
- **低质量扫描**：提升低分辨率扫描文档的文字清晰度
- **传真文档**：处理传真产生的模糊文字

### 3. 企业文档处理

- **历史档案**：数字化处理企业历史档案
- **合同文档**：提高旧合同的文字识别质量
- **报表处理**：增强旧报表的可读性

## 示例输出

### 处理前后对比

**处理前**：
- 文字模糊，对比度低
- 有明显噪点
- OCR识别准确率：65%

**处理后**：
- 文字清晰，对比度适中
- 噪点明显减少
- OCR识别准确率：95%

### 输出格式示例

```python
{
  "input_file": "old_book.pdf",
  "output_file": "enhanced_book.pdf",
  "accuracy": 95.2,
  "time": 15.3,
  "pages_processed": 100,
  "enhance_level": "high",
  "language": "chi_sim+eng",
  "dpi": 300
}
```

## 注意事项

- **处理时间**：高增强级别和高DPI会增加处理时间
- **系统资源**：处理大型PDF文件需要较多内存
- **语言支持**：需要下载相应的语言训练数据
- **识别准确率**：严重模糊的文档可能无法达到100%的识别准确率

## 性能优化

1. **并行处理**：使用多线程加速批量处理
2. **缓存机制**：缓存处理结果，避免重复处理
3. **GPU加速**：如果可用，使用GPU加速图像处理
4. **渐进式处理**：先处理小部分页面评估效果，再处理全部

## 总结

PDF OCR 增强工具是解决老旧PDF文字清晰度问题的专业解决方案。通过先进的图像处理和OCR技术，它能够显著提升低质量PDF文档的文字识别效果，为古籍数字化、文档修复和企业文档处理等场景提供有力支持。

无论是处理单份文档还是批量处理大量文件，该工具都能提供高质量的文字增强效果，帮助用户从模糊的PDF中提取清晰、可编辑的文字内容。