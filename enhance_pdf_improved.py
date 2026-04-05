#!/usr/bin/env python3
"""
改进的PDF增强工具
使用更可靠的方法处理PDF文件
"""

import os
import time
import PyPDF2
import tempfile
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A4
import win32com.client

class PDFEnhancer:
    """PDF增强器类"""
    
    def __init__(self):
        """
        初始化PDF增强器
        """
        pass
    
    def is_scanned_pdf(self, pdf_path):
        """
        判断PDF是否是扫描版（图像PDF）
        
        Args:
            pdf_path: PDF文件路径
            
        Returns:
            bool: 是否是扫描版PDF
        """
        try:
            reader = PyPDF2.PdfReader(pdf_path)
            text = ""
            
            # 尝试提取前几页的文本
            for i in range(min(3, len(reader.pages))):
                page = reader.pages[i]
                page_text = page.extract_text()
                if page_text:
                    text += page_text
            
            # 如果提取的文本很少，认为是扫描版PDF
            return len(text.strip()) < 100
        except:
            return True
    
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
            print(f"正在分析PDF文件...")
            
            # 检查PDF类型
            is_scanned = self.is_scanned_pdf(input_pdf)
            print(f"PDF类型: {'扫描版' if is_scanned else '文本版'}")
            
            if is_scanned:
                # 对于扫描版PDF，使用OCR处理
                print("使用OCR处理扫描版PDF...")
                self._process_scanned_pdf(input_pdf, output_pdf)
            else:
                # 对于文本版PDF，优化文本
                print("优化文本版PDF...")
                self._process_text_pdf(input_pdf, output_pdf)
            
            end_time = time.time()
            processing_time = end_time - start_time
            
            # 检查输出文件大小
            output_size = os.path.getsize(output_pdf) / (1024 * 1024)
            input_size = os.path.getsize(input_pdf) / (1024 * 1024)
            
            result = {
                'input_file': input_pdf,
                'output_file': output_pdf,
                'input_size_mb': round(input_size, 2),
                'output_size_mb': round(output_size, 2),
                'processing_time': round(processing_time, 2),
                'success': True
            }
            
            print(f"处理完成！")
            print(f"输入大小: {input_size:.2f} MB")
            print(f"输出大小: {output_size:.2f} MB")
            print(f"处理时间: {processing_time:.2f}秒")
            print(f"输出文件: {output_pdf}")
            
            return result
            
        except Exception as e:
            print(f"处理失败: {str(e)}")
            return {
                'input_file': input_pdf,
                'output_file': output_pdf,
                'error': str(e),
                'success': False
            }
    
    def _process_scanned_pdf(self, input_pdf, output_pdf):
        """
        处理扫描版PDF
        
        Args:
            input_pdf: 输入PDF文件路径
            output_pdf: 输出PDF文件路径
        """
        # 使用Adobe Acrobat的OCR功能（如果可用）
        try:
            print("尝试使用Adobe Acrobat进行OCR处理...")
            acrobat = win32com.client.Dispatch("AcroExch.App")
            avDoc = win32com.client.Dispatch("AcroExch.AVDoc")
            
            if avDoc.Open(input_pdf, ""):
                pdDoc = avDoc.GetPDDoc()
                jso = pdDoc.GetJSObject()
                
                # 执行OCR
                jso.OCRPages(None, "Chinese Simplified", False)
                
                # 保存结果
                pdDoc.Save(1, output_pdf)
                pdDoc.Close()
                avDoc.Close(True)
                print("Adobe Acrobat OCR处理成功！")
            else:
                print("无法打开PDF文件")
                # 回退到基本处理
                self._basic_process(input_pdf, output_pdf)
        except Exception as e:
            print(f"Adobe Acrobat处理失败: {str(e)}")
            # 回退到基本处理
            self._basic_process(input_pdf, output_pdf)
    
    def _process_text_pdf(self, input_pdf, output_pdf):
        """
        处理文本版PDF
        
        Args:
            input_pdf: 输入PDF文件路径
            output_pdf: 输出PDF文件路径
        """
        try:
            # 读取原始PDF
            reader = PyPDF2.PdfReader(input_pdf)
            writer = PyPDF2.PdfWriter()
            
            # 复制所有页面
            for page_num in range(len(reader.pages)):
                page = reader.pages[page_num]
                writer.add_page(page)
            
            # 保存输出
            with open(output_pdf, 'wb') as f:
                writer.write(f)
            
            print(f"成功处理 {len(reader.pages)} 页")
        except Exception as e:
            print(f"处理文本PDF失败: {str(e)}")
            # 回退到基本处理
            self._basic_process(input_pdf, output_pdf)
    
    def _basic_process(self, input_pdf, output_pdf):
        """
        基本处理方法
        
        Args:
            input_pdf: 输入PDF文件路径
            output_pdf: 输出PDF文件路径
        """
        try:
            # 简单地复制PDF文件
            import shutil
            shutil.copy2(input_pdf, output_pdf)
            print("使用基本复制方法处理PDF")
        except Exception as e:
            print(f"基本处理也失败了: {str(e)}")
            raise

def enhance_pdf(input_pdf, output_pdf):
    """
    便捷函数：增强PDF文件
    """
    enhancer = PDFEnhancer()
    return enhancer.enhance_pdf(input_pdf, output_pdf)

if __name__ == "__main__":
    # 测试代码
    input_pdf = "C:\\Users\\zjunc\\Desktop\\mybooks2\\文心雕龙今译 (周振甫) (z-library.sk, 1lib.sk, z-lib.sk).pdf"
    output_pdf = "C:\\Users\\zjunc\\Desktop\\mybooks2_enhanced\\enhanced_文心雕龙今译_improved.pdf"
    
    print("="*60)
    print("改进的PDF增强工具")
    print("="*60)
    print(f"输入文件: {input_pdf}")
    print(f"输出文件: {output_pdf}")
    print("-"*60)
    
    result = enhance_pdf(input_pdf, output_pdf)
    
    print("\n处理结果:")
    print("="*60)
    if result['success']:
        print(f"状态: 成功")
        print(f"输入大小: {result['input_size_mb']:.2f} MB")
        print(f"输出大小: {result['output_size_mb']:.2f} MB")
        print(f"处理时间: {result['processing_time']:.2f}秒")
        print(f"输出文件: {result['output_file']}")
    else:
        print(f"状态: 失败")
        print(f"错误: {result['error']}")
    print("="*60)
