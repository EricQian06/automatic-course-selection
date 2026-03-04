#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
自动选课工具 V6 - 主入口
Author: Claude
Description: 模块化重构版本，支持动态获取课程分类、智能等待、"查看更多"按钮处理
"""

import tkinter as tk

from gui.main_window import MainWindow


def main():
    """主函数"""
    root = tk.Tk()
    app = MainWindow(root)
    app.run()


if __name__ == "__main__":
    main()
