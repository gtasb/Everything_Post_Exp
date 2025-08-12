import base64
import io
import zipfile
import os
import subprocess
import zip_data

zip_data = zip_data.zip_data

def extract_zip_in_memory():
    try:
        # 将 Base64 数据转换为字节流
        zip_bytes = base64.b64decode(zip_data)
        # 将字节流封装为内存文件对象
        zip_file = io.BytesIO(zip_bytes)
        
        # 使用 zipfile 读取内存中的 ZIP 文件
        with zipfile.ZipFile(zip_file) as zf:
            # 创建提取目录（如果不存在）
            extract_dir = 'everything_extracted'
            os.makedirs(extract_dir, exist_ok=True)
            
            # 遍历 ZIP 文件中的每个条目并提取
            for file_info in zf.infolist():
                file_path = os.path.join(extract_dir, file_info.filename)
                # 处理目录结构
                if file_info.filename.endswith('/'):
                    os.makedirs(file_path, exist_ok=True)
                else:
                    # 写入文件
                    os.makedirs(os.path.dirname(file_path), exist_ok=True)
                    with open(file_path, 'wb') as f:
                        f.write(zf.read(file_info.filename))
        
        # 检查 everything.exe 是否存在
        exe_path = os.path.join(extract_dir, 'Everything.exe')
        if not os.path.exists(exe_path):
            raise FileNotFoundError(f"未在解压目录找到 Everything.exe 文件")
            
        # 执行安装命令
        print("正在安装 Everything 客户端服务...")
        result = subprocess.run(
            [exe_path, "-install-client-service"],
            cwd=extract_dir,
            capture_output=True,
            text=True,
            check=True
        )
        
        print("安装成功！输出信息：")
        print(result.stdout)
        
    except zipfile.BadZipFile as e:
        print(f"错误：ZIP 文件损坏或格式错误：{str(e)}")
    except FileNotFoundError as e:
        print(f"文件未找到错误：{str(e)}")
    except subprocess.CalledProcessError as e:
        print(f"执行命令失败，错误代码 {e.returncode}：")
        print(f"标准错误输出：{e.stderr}")
    except PermissionError as e:
        print(f"权限不足，无法完成操作：{str(e)}")
    except Exception as e:
        print(f"发生未知错误：{str(e)}")
        print(f"错误类型：{type(e).__name__}")
        return False
        
    return True

# 主程序入口
if __name__ == "__main__":
    if extract_zip_in_memory():
        print("程序已成功完成所有操作！")
    else:
        print("程序执行过程中发生错误，请检查错误信息")