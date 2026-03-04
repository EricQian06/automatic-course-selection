#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
日志显示模块
"""

import tkinter as tk
import time


class Logger:
    """日志显示类"""

    def __init__(self, log_text):
        """
        Args:
            log_text: tkinter Text组件
        """
        self.log_text = log_text

    def update(self, message, status="retry"):
        """
        更新日志

        Args:
            message: 日志消息
            status: 日志状态
        """
        timestamp = time.strftime("%H:%M:%S")
        color = "black"

        if status == "success":
            color = "green"
        elif status == "conflict":
            color = "red"
        elif status == "error":
            color = "red"
        elif status == "retry":
            color = "blue"

        self.log_text.insert(tk.END, f"[{timestamp}] {message}\n", ("color",))
        self.log_text.tag_config("color", foreground=color)
        self.log_text.see(tk.END)
        self.log_text.update()

    def clear(self):
        """清空日志"""
        self.log_text.delete(1.0, tk.END)
