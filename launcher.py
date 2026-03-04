#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
自动选课工具 - 启动器
自动检查依赖并启动程序
"""

import sys
import subprocess
import os

def install_dependencies():
    """安装依赖"""
    print("Installing dependencies...")
    try:
        subprocess.check_call([sys.executable, "-m", "pip", "install", "-r", "requirements.txt"])
        print("Dependencies installed successfully!")
        return True
    except subprocess.CalledProcessError:
        print("Failed to install dependencies.")
        return False

def check_dependencies():
    """检查依赖"""
    try:
        import selenium
        from webdriver_manager.chrome import ChromeDriverManager
        return True
    except ImportError:
        return False

def main():
    os.chdir(os.path.dirname(os.path.abspath(__file__)))

    print("=" * 50)
    print("       Auto Course Selector - Launcher")
    print("=" * 50)
    print()

    # 检查依赖
    if not check_dependencies():
        print("Dependencies not found. Installing...")
        if not install_dependencies():
            input("Press Enter to exit...")
            return

    # 启动主程序
    print("Starting course selector...")
    print()

    # 启动新的 main.py 而不是旧的 auto_course_selector.py
    script_dir = os.path.dirname(os.path.abspath(__file__))
    main_script = os.path.join(script_dir, "main.py")
    subprocess.call([sys.executable, main_script])

if __name__ == "__main__":
    main()
