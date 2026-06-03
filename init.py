# initialize_project_pip.py
import os
import platform
import subprocess
import sys
import venv

def run_command(command, cwd=None):
    """运行命令并检查错误"""
    try:
        result = subprocess.run(command, shell=True, cwd=cwd, check=True,
                              stdout=subprocess.PIPE, stderr=subprocess.PIPE)
        return result.stdout.decode('utf-8')
    except subprocess.CalledProcessError as e:
        print(f"错误：命令 '{command}' 执行失败")
        print(f"stderr: {e.stderr.decode('utf-8')}")
        sys.exit(1)

def remove_venv():
    """删除虚拟环境"""
    try:
        print("正在删除虚拟环境...")
        if os.path.exists(".venv"):
            if platform.system() == "Windows":
                subprocess.run(["rmdir", "/s", "/q", ".venv"], shell=True)
            else:
                subprocess.run(["rm", "-rf", ".venv"])
            print("虚拟环境删除成功。")
        else:
            print("虚拟环境不存在。")
    except Exception as e:
        print(f"错误：删除虚拟环境时发生异常 - {str(e)}")
        sys.exit(1)


def check_python_installed():
    """检查 Python 是否已安装"""
    try:
        subprocess.run(["python", "--version"], check=True, 
                       stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        return True
    except (subprocess.CalledProcessError, FileNotFoundError):
        try:
            subprocess.run(["python3", "--version"], check=True, 
                           stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
            return True
        except (subprocess.CalledProcessError, FileNotFoundError):
            return False
    except Exception as e:
        print(f"警告：检查 Python 安装时发生异常 - {str(e)}")
        return False

def check_pip_installed():
    """检查 pip 是否已安装"""
    try:
        subprocess.run(["pip", "--version"], check=True, 
                       stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        return True
    except (subprocess.CalledProcessError, FileNotFoundError):
        try:
            subprocess.run(["pip3", "--version"], check=True, 
                           stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
            return True
        except (subprocess.CalledProcessError, FileNotFoundError):
            return False
    except Exception as e:
        print(f"警告：检查 pip 安装时发生异常 - {str(e)}")
        return False

def install_pip():
    """安装 pip 工具"""
    try:
        print("正在安装 pip...")
        if sys.platform.startswith("win"):
            install_cmd = "python -m ensurepip --upgrade"
        else:
            install_cmd = "python3 -m ensurepip --upgrade"
        
        run_command(install_cmd)
        print("pip 安装完成!")
    except Exception as e:
        print(f"错误：安装 pip 时发生异常 - {str(e)}")
        print("提示：请手动安装 pip，参考：https://pip.pypa.io/en/stable/installation/")
        sys.exit(1)

def create_venv():
    """创建虚拟环境"""
    try:
        print("正在创建虚拟环境...")
        if sys.platform.startswith("win"):
            run_command("python -m venv .venv")
        else:
            run_command("python3 -m venv .venv")
        print("虚拟环境创建完成!")
    except Exception as e:
        print(f"错误：创建虚拟环境时发生异常 - {str(e)}")
        sys.exit(1)

def activate_venv():
    """激活虚拟环境"""
    try:
        if sys.platform.startswith("win"):
            activate_script = ".venv\\Scripts\\activate"
        else:
            activate_script = ".venv/bin/activate"
        
        if os.path.exists(activate_script):
            # 在 Windows 上，使用 call 来激活环境
            if sys.platform.startswith("win"):
                subprocess.call([activate_script], shell=True)
            print("虚拟环境已激活!")
        else:
            print("警告：虚拟环境激活脚本不存在")
    except Exception as e:
        print(f"警告：激活虚拟环境时发生异常 - {str(e)}")
        print("提示：您可以手动激活虚拟环境")

def upgrade_pip():
    """升级 pip 到最新版本"""
    try:
        print("正在升级 pip...")
        if sys.platform.startswith("win"):
            run_command(".venv\\Scripts\\python.exe -m pip install --upgrade pip")
        else:
            run_command(".venv/bin/python -m pip install --upgrade pip")
        print("pip 升级完成!")
    except Exception as e:
        print(f"警告：升级 pip 时发生异常 - {str(e)}")

def detect_dependency_file():
    """检测项目依赖文件类型"""
    dependency_files = [
        ("pyproject.toml", "toml"),
        ("requirements.txt", "txt"),
        ("requirements-dev.txt", "txt"),
        ("setup.py", "setup")
    ]
    
    for file_path, file_type in dependency_files:
        if os.path.exists(file_path):
            print(f"检测到依赖文件：{file_path}")
            return file_path, file_type
    
    return None, None

def install_dependencies():
    """安装项目依赖"""
    try:
        print("正在检测依赖文件...")
        dep_file, file_type = detect_dependency_file()
        
        if not dep_file:
            print("错误：未找到任何依赖文件")
            print("支持的文件：pyproject.toml, requirements.txt, requirements-dev.txt, setup.py")
            sys.exit(1)
        
        print(f"正在安装项目依赖 ({dep_file})...")
        
        # 根据文件类型选择安装命令
        if sys.platform.startswith("win"):
            pip_path = ".venv\\Scripts\\pip.exe"
            python_path = ".venv\\Scripts\\python.exe"
        else:
            pip_path = ".venv/bin/pip"
            python_path = ".venv/bin/python"
        
        if file_type == "toml":
            # pyproject.toml 需要使用 uv 或 pip 的特殊处理
            run_command(f'{pip_path} install -r {dep_file}')
        elif file_type == "txt":
            # requirements.txt 直接安装
            run_command(f'{pip_path} install -r {dep_file}')
        elif file_type == "setup":
            # setup.py 使用 python setup.py develop
            run_command(f'{python_path} {dep_file} develop')
        
        print("依赖安装完成!")
    except Exception as e:
        print(f"错误：安装依赖时发生异常 - {str(e)}")
        sys.exit(1)

def main():
    """主函数"""
    try:
        print("开始初始化项目 (pip 版本)...")

        # 删除虚拟环境
        remove_venv()
        
        # 检查 Python 是否已安装
        if not check_python_installed():
            print("错误：未检测到 Python 环境")
            print("请先安装 Python: https://www.python.org/downloads/")
            sys.exit(1)
        
        # 检查 pip 是否已安装
        if not check_pip_installed():
            print("未检测到 pip，正在尝试安装...")
            install_pip()
        
        # 创建虚拟环境
        create_venv()
        
        # 激活虚拟环境
        activate_venv()
        
        # 升级 pip
        upgrade_pip()
        
        # 安装依赖
        install_dependencies()
        
        print("\n" + "="*50)
        print("项目初始化完成!")
        print("="*50)
        
        input("\n按任意键退出...")
        sys.exit(0)
    except Exception as e:
        print(f"错误：项目初始化过程中发生异常 - {str(e)}")
        sys.exit(1)

if __name__ == "__main__":
    main()
