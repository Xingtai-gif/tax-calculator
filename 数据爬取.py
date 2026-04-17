import os
from pdf2docx import Converter

def convert_pdf_to_word(pdf_file_path, docx_file_path):
    """
    将 PDF 文件转换为 DOCX 文件
    """
    # 检查源文件是否存在
    if not os.path.exists(pdf_file_path):
        print(f"❌ 错误: 找不到源文件 - {pdf_file_path}")
        return

    try:
        print(f"🔄 正在转换: {os.path.basename(pdf_file_path)} ...")
        
        # 初始化转换器
        cv = Converter(pdf_file_path)
        
        # 执行转换
        cv.convert(docx_file_path, start=0, end=None)
        
        # 关闭转换器释放资源
        cv.close()
        
        print(f"✅ 成功! 文件已保存至: {docx_file_path}")
        
    except Exception as e:
        print(f"❌ 转换失败: {e}")

if __name__ == "__main__":
    # --- 配置区域 ---
    
    # 1. 你的 PDF 文件路径 (保持不变)
    input_pdf = r"D:\xwechat_files\wxid_n05qznikdpw522_7133\msg\file\2026-04\2026届中考历史全六册复习提纲.pdf" 
    
    # 2. 修改后的保存路径 (建议保存到桌面或D盘根目录，并加上文件名)
    # 方案A: 保存到 D盘根目录
    output_docx = r"D:\历史复习提纲.docx"
    
    # 方案B: 保存到桌面 (请根据你的电脑用户名修改下面的 YourName)
    # output_docx = r"C:\Users\YourName\Desktop\历史复习提纲.docx"
    
    # --- 执行转换 ---
    convert_pdf_to_word(input_pdf, output_docx)