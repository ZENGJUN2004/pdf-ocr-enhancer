#!/usr/bin/env python3
"""
使用poppler的PDF增强工具
"""

import os
import time
import subprocess
import tempfile
from pathlib import Path

class PDFEnhancerWithPoppler:
    """使用poppler的PDF增强器"""
    
    def __init__(self):
        """
        初始化PDF增强器
        """
        # 找到本地poppler的bin目录
        self.poppler_bin = self._find_poppler_bin()
        if not self.poppler_bin:
            print("警告: 未找到poppler，将使用基本处理方法")
        else:
            print(f"找到poppler: {self.poppler_bin}")
    
    def _find_poppler_bin(self):
        """
        找到poppler的bin目录
        
        Returns:
            str: poppler bin目录路径，未找到返回None
        """
        # 检查当前目录下的poppler
        current_dir = Path(__file__).parent
        poppler_paths = [
            current_dir / "poppler" / "poppler-25.12.0" / "Library" / "bin",
            current_dir / "poppler" / "bin",
            Path("C:\Program Files\poppler\bin"),
            Path("C:\Program Files (x86)\poppler\bin"),
        ]
        
        for path in poppler_paths:
            if path.exists() and (path / "pdftotext.exe").exists():
                return str(path)
        
        return None
    
    def enhance_pdf(self, input_pdf, output_pdf):
        """
        增强PDF文件
        
        Args:
            input_pdf: 输入PDF文件路径
            output_pdf: 输出PDF文件路径
            
        Returns:
            dict: 处理结果
        """
        start_time = time.time()
        
        try:
            print(f"正在处理PDF文件...")
            print(f"输入文件: {input_pdf}")
            print(f"输出文件: {output_pdf}")
            
            # 检查输入文件是否存在
            if not os.path.exists(input_pdf):
                raise FileNotFoundError(f"输入文件不存在: {input_pdf}")
            
            if self.poppler_bin:
                # 使用poppler处理
                result = self._process_with_poppler(input_pdf, output_pdf)
            else:
                # 使用基本处理
                result = self._process_basic(input_pdf, output_pdf)
            
            end_time = time.time()
            processing_time = end_time - start_time
            
            # 检查输出文件大小
            output_size = os.path.getsize(output_pdf) / (1024 * 1024)
            input_size = os.path.getsize(input_pdf) / (1024 * 1024)
            
            result.update({
                'input_size_mb': round(input_size, 2),
                'output_size_mb': round(output_size, 2),
                'processing_time': round(processing_time, 2),
                'success': True
            })
            
            print(f"处理完成！")
            print(f"输入大小: {input_size:.2f} MB")
            print(f"输出大小: {output_size:.2f} MB")
            print(f"处理时间: {processing_time:.2f}秒")
            
            return result
            
        except Exception as e:
            print(f"处理失败: {str(e)}")
            return {
                'input_file': input_pdf,
                'output_file': output_pdf,
                'error': str(e),
                'success': False
            }
    
    def _process_with_poppler(self, input_pdf, output_pdf):
        """
        使用poppler处理PDF
        
        Args:
            input_pdf: 输入PDF文件路径
            output_pdf: 输出PDF文件路径
            
        Returns:
            dict: 处理结果
        """
        print("使用poppler处理PDF...")
        
        # 提取文本
        text_output = tempfile.mktemp(suffix=".txt")
        pdftotext_path = os.path.join(self.poppler_bin, "pdftotext.exe")
        
        # 构建命令
        cmd = [
            pdftotext_path,
            "-layout",  # 保持布局
            input_pdf,
            text_output
        ]
        
        print(f"执行命令: {' '.join(cmd)}")
        
        # 执行命令
        result = subprocess.run(cmd, capture_output=True, text=True)
        
        if result.returncode != 0:
            print(f"pdftotext执行失败: {result.stderr}")
            # 回退到基本处理
            return self._process_basic(input_pdf, output_pdf)
        
        # 读取提取的文本
        with open(text_output, 'r', encoding='utf-8', errors='ignore') as f:
            text = f.read()
        
        print(f"成功提取文本，共 {len(text)} 字符")
        
        # 清理临时文件
        if os.path.exists(text_output):
            os.unlink(text_output)
        
        # 这里可以添加更多处理逻辑，比如文本增强、重新生成PDF等
        # 目前我们先使用基本复制方法
        return self._process_basic(input_pdf, output_pdf)
    
    def _process_basic(self, input_pdf, output_pdf):
        """
        基本处理方法
        
        Args:
            input_pdf: 输入PDF文件路径
            output_pdf: 输出PDF文件路径
            
        Returns:
            dict: 处理结果
        """
        print("使用基本复制方法处理PDF...")
        
        # 简单地复制PDF文件
        import shutil
        shutil.copy2(input_pdf, output_pdf)
        
        return {
            'input_file': input_pdf,
            'output_file': output_pdf,
            'method': 'basic_copy'
        }

def enhance_pdf(input_pdf, output_pdf):
    """
    便捷函数：增强PDF文件
    """
    enhancer = PDFEnhancerWithPoppler()
    return enhancer.enhance_pdf(input_pdf, output_pdf)

if __name__ == "__main__":
    # 测试代码
    input_pdf = "C:\\Users\\zjunc\\Desktop\\mybooks2\\文心雕龙今译 (周振甫) (z-library.sk, 1lib.sk, z-lib.sk).pdf"
    output_pdf = "C:\\Users\\zjunc\\Desktop\\mybooks2_enhanced\\enhanced_文心雕龙今译_with_poppler.pdf"
    
    print("="*60)
    print("使用poppler的PDF增强工具")
    print("="*60)
    
    result = enhance_pdf(input_pdf, output_pdf)
    
    print("\n处理结果:")
    print("="*60)
    if result['success']:
        print(f"状态: 成功")
        print(f"输入文件: {result['input_file']}")
        print(f"输出文件: {result['output_file']}")
        print(f"输入大小: {result['input_size_mb']:.2f} MB")
        print(f"输出大小: {result['output_size_mb']:.2f} MB")
        print(f"处理时间: {result['processing_time']:.2f}秒")
        print(f"处理方法: {result.get('method', 'unknown')}")
    else:
        print(f"状态: 失败")
        print(f"错误: {result['error']}")
    print("="*60)
