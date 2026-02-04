import zipfile
import os
import sys

def create_zip():
    # 获取当前脚本所在目录
    base_dir = os.path.dirname(os.path.abspath(__file__))
    os.chdir(base_dir)
    
    output_filename = "金榜题名_安装包.zip"
    
    # 需要排除的文件/文件夹
    excludes = {
        '__pycache__', 
        '.git', 
        '.vscode', 
        '.trae',
        output_filename, 
        'package.py',
        'download_assets.py'
    }
    
    print(f"正在打包到: {output_filename} ...")
    
    # 清理旧文件
    if os.path.exists(output_filename):
        try:
            os.remove(output_filename)
            print(f"  已删除旧的 {output_filename}")
        except Exception as e:
            print(f"  无法删除 {output_filename}: {e}")
            return

    # 清理可能的临时文件夹（如果之前解压过）
    temp_dir = output_filename.replace('.zip', '')
    if os.path.exists(temp_dir) and os.path.isdir(temp_dir):
         try:
            import shutil
            shutil.rmtree(temp_dir)
            print(f"  已删除临时文件夹 {temp_dir}")
         except Exception as e:
            print(f"  无法删除文件夹 {temp_dir}: {e}")

    with zipfile.ZipFile(output_filename, 'w', zipfile.ZIP_DEFLATED) as zipf:
        for root, dirs, files in os.walk('.'):
            # 过滤文件夹
            dirs[:] = [d for d in dirs if d not in excludes]
            
            for file in files:
                if file in excludes:
                    continue
                if file.endswith('.zip') or file.endswith('.pyc'):
                    continue
                    
                file_path = os.path.join(root, file)
                # 在 zip 中的路径
                arcname = os.path.relpath(file_path, '.')
                
                print(f"  添加: {arcname}")
                zipf.write(file_path, arcname)
                
    print(f"\n打包完成！文件大小: {os.path.getsize(output_filename) / 1024:.2f} KB")
    print(f"文件位置: {os.path.abspath(output_filename)}")

if __name__ == "__main__":
    create_zip()
