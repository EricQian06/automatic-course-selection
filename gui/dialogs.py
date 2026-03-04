#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
对话框模块
"""

import tkinter as tk
from tkinter import messagebox, ttk
from selenium.webdriver.common.by import By

from page import find_select_buttons, expand_course


class CourseSearchDialog:
    """课程搜索对话框 - 用于选择分类和输入课程名称"""
    def __init__(self, parent, categories, callback):
        self.dialog = tk.Toplevel(parent)
        self.dialog.title("🔍 搜索课程")
        self.dialog.geometry("500x450")
        self.dialog.transient(parent)
        self.dialog.grab_set()
        self.dialog.configure(bg="#f5f5f5")

        self.callback = callback
        self.categories = categories if categories else []

        self.create_widgets()

        # 居中显示
        self.dialog.update_idletasks()
        x = (self.dialog.winfo_screenwidth() // 2) - (500 // 2)
        y = (self.dialog.winfo_screenheight() // 2) - (450 // 2)
        self.dialog.geometry(f"500x450+{x}+{y}")

    def create_widgets(self):
        # 标题
        header = tk.Frame(self.dialog, bg="#2196F3", pady=15)
        header.pack(fill=tk.X)

        tk.Label(header, text="🔍 搜索课程",
                font=("Microsoft YaHei", 14, "bold"),
                bg="#2196F3", fg="white").pack()

        tk.Label(header, text="请选择课程分类并输入要搜索的课程名称",
                font=("Microsoft YaHei", 9),
                bg="#2196F3", fg="#E3F2FD").pack(pady=(5, 0))

        # 内容区域
        content = tk.Frame(self.dialog, bg="#f5f5f5", padx=20, pady=20)
        content.pack(fill=tk.BOTH, expand=True)

        # 课程分类选择
        cat_frame = tk.Frame(content, bg="#f5f5f5")
        cat_frame.pack(fill=tk.X, pady=(0, 15))

        tk.Label(cat_frame, text="📁 课程分类",
                font=("Microsoft YaHei", 10, "bold"),
                bg="#f5f5f5", fg="#333").pack(anchor=tk.W)

        self.category_var = tk.StringVar()

        if self.categories:
            # 有分类数据，显示下拉选择
            cat_options = ["全部分类"] + [
                cat.get("name", str(cat)) if isinstance(cat, dict) else str(cat)
                for cat in self.categories
            ]
            self.category_combo = ttk.Combobox(cat_frame,
                                               textvariable=self.category_var,
                                               values=cat_options,
                                               font=("Microsoft YaHei", 10),
                                               state="readonly")
            self.category_combo.set("全部分类")
            self.category_combo.pack(fill=tk.X, pady=5)
        else:
            # 无分类数据，显示输入框
            tk.Label(cat_frame, text="（未检测到课程分类，可手动输入或留空）",
                    font=("Microsoft YaHei", 9),
                    bg="#f5f5f5", fg="#999").pack(anchor=tk.W)
            self.category_entry = tk.Entry(cat_frame,
                                           textvariable=self.category_var,
                                           font=("Microsoft YaHei", 10))
            self.category_entry.pack(fill=tk.X, pady=5)

        # 课程名称输入
        name_frame = tk.Frame(content, bg="#f5f5f5")
        name_frame.pack(fill=tk.X, pady=(15, 0))

        tk.Label(name_frame, text="📖 课程名称/代码",
                font=("Microsoft YaHei", 10, "bold"),
                bg="#f5f5f5", fg="#333").pack(anchor=tk.W)

        tk.Label(name_frame, text="输入课程名称、课程代码或关键词",
                font=("Microsoft YaHei", 9),
                bg="#f5f5f5", fg="#666").pack(anchor=tk.W, pady=(0, 5))

        self.keyword_var = tk.StringVar()
        self.keyword_entry = tk.Entry(name_frame,
                                      textvariable=self.keyword_var,
                                      font=("Microsoft YaHei", 11),
                                      relief="solid", bd=1,
                                      highlightthickness=1,
                                      highlightcolor="#2196F3")
        self.keyword_entry.pack(fill=tk.X, pady=5, ipady=5)
        self.keyword_entry.focus_set()

        # 提示信息
        tip_frame = tk.Frame(content, bg="#FFF3E0", padx=10, pady=8,
                             relief="solid", bd=1)
        tip_frame.pack(fill=tk.X, pady=20)

        tk.Label(tip_frame,
                text='💡 提示: 输入关键词后点击"开始搜索"，程序会自动查找匹配的课程',
                font=("Microsoft YaHei", 9),
                bg="#FFF3E0", fg="#E65100", wraplength=400).pack()

        # 按钮区域
        button_frame = tk.Frame(content, bg="#f5f5f5", pady=10)
        button_frame.pack(fill=tk.X)

        tk.Button(button_frame, text="开始搜索",
                  command=self.on_search,
                  bg="#2196F3", fg="white",
                  font=("Microsoft YaHei", 11, "bold"),
                  relief="flat", cursor="hand2",
                  padx=30, pady=8).pack(side=tk.LEFT, padx=5)

        tk.Button(button_frame, text="取消",
                  command=self.on_cancel,
                  bg="#f5f5f5", fg="#333",
                  font=("Microsoft YaHei", 11),
                  relief="flat", cursor="hand2",
                  padx=30, pady=8).pack(side=tk.LEFT, padx=5)

        # 绑定回车键
        self.dialog.bind('<Return>', lambda e: self.on_search())

    def on_search(self):
        category = self.category_var.get().strip()
        keyword = self.keyword_var.get().strip()

        if not keyword:
            messagebox.showwarning("提示", "请输入课程名称或代码")
            return

        # 处理"全部分类"
        if category == "全部分类":
            category = ""

        self.dialog.destroy()
        if self.callback:
            self.callback(category, keyword)

    def on_cancel(self):
        self.dialog.destroy()
        if self.callback:
            self.callback(None, None)


class CategorySelectionDialog:
    """课程分类选择对话框（动态获取课程分类）"""
    def __init__(self, parent, callback, categories=None):
        self.dialog = tk.Toplevel(parent)
        self.dialog.title("选择课程分类")
        self.dialog.geometry("400x500")
        self.dialog.transient(parent)
        self.dialog.grab_set()

        self.callback = callback
        self.categories = categories if categories else []
        self.create_widgets()

    def create_widgets(self):
        title_frame = tk.Frame(self.dialog, pady=10)
        title_frame.pack(fill=tk.X)
        tk.Label(title_frame, text="请选择课程分类",
                 font=("Arial", 12, "bold")).pack()

        # 课程分类列表
        list_frame = tk.Frame(self.dialog, pady=10)
        list_frame.pack(fill=tk.BOTH, expand=True)

        scrollbar = tk.Scrollbar(list_frame)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)

        self.listbox = tk.Listbox(list_frame, font=("Arial", 11),
                                  yscrollcommand=scrollbar.set)
        self.listbox.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        scrollbar.config(command=self.listbox.yview)

        # 使用动态获取的课程分类
        if self.categories:
            for cat in self.categories:
                if isinstance(cat, dict):
                    cat_name = cat.get("name", "")
                else:
                    cat_name = str(cat)
                if cat_name:
                    self.listbox.insert(tk.END, cat_name)

        # 按钮
        button_frame = tk.Frame(self.dialog, pady=10)
        button_frame.pack()

        tk.Button(button_frame, text="确定",
                  command=self.on_confirm,
                  bg="#4CAF50", fg="white",
                  font=("Arial", 12), width=10).pack(side=tk.LEFT, padx=5)
        tk.Button(button_frame, text="取消",
                  command=self.on_cancel,
                  font=("Arial", 12), width=10).pack(side=tk.LEFT, padx=5)

    def on_confirm(self):
        selection = self.listbox.curselection()
        if selection:
            category = self.listbox.get(selection[0])
            self.dialog.destroy()
            if self.callback:
                self.callback(category)
        else:
            messagebox.showwarning("提示", "请选择课程分类")

    def on_cancel(self):
        self.dialog.destroy()
        if self.callback:
            self.callback(None)


class CourseConfirmDialog:
    """课程确认对话框"""
    def __init__(self, parent, driver, course, callback):
        self.dialog = tk.Toplevel(parent)
        self.dialog.title("确认课程")
        self.dialog.geometry("650x550")
        self.dialog.transient(parent)
        self.dialog.grab_set()

        self.driver = driver
        self.course = course
        self.callback = callback
        self.current_button_index = 0
        self.create_widgets()

    def create_widgets(self):
        # 标题
        title_frame = tk.Frame(self.dialog, pady=10)
        title_frame.pack(fill=tk.X)
        tk.Label(title_frame, text="请确认课程信息",
                 font=("Arial", 12, "bold")).pack()

        # 课程信息
        info_frame = tk.Frame(self.dialog, pady=10, padx=20)
        info_frame.pack(fill=tk.BOTH, expand=True)

        self.info_text = tk.Text(info_frame, font=("Arial", 10),
                                  height=10, wrap=tk.WORD)
        info_scrollbar = tk.Scrollbar(info_frame, command=self.info_text.yview)
        self.info_text.configure(yscrollcommand=info_scrollbar.set)

        self.info_text.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        info_scrollbar.pack(side=tk.RIGHT, fill=tk.Y)

        self.info_text.insert(1.0, self.course.to_display_text())
        self.info_text.config(state=tk.DISABLED)

        # 选课按钮选择
        button_frame = tk.Frame(self.dialog, pady=10)
        button_frame.pack(fill=tk.X, padx=20)

        self.btn_listbox = tk.Listbox(button_frame, font=("Arial", 10), height=5)
        self.btn_listbox.pack(fill=tk.X, pady=5)

        # 获取选课按钮
        buttons = find_select_buttons(self.driver, self.course)

        for i, btn in enumerate(buttons):
            try:
                # 获取按钮所在行的信息
                row = btn.find_element(By.XPATH, "./ancestor::tr")
                cells = row.find_elements(By.TAG_NAME, "td")
                if len(cells) > 10:
                    info = f"班级{i+1}: {cells[1].text} - {cells[2].text}"
                    self.btn_listbox.insert(tk.END, info)
            except:
                self.btn_listbox.insert(tk.END, f"选课按钮 {i+1}")

        # 确认按钮
        button_row = tk.Frame(self.dialog, pady=10)
        button_row.pack()

        tk.Button(button_row, text="确认这是我要选的课",
                  command=self.on_confirm,
                  bg="#4CAF50", fg="white",
                  font=("Arial", 12), width=20).pack(side=tk.LEFT, padx=5)
        tk.Button(button_row, text="下一个课程",
                  command=self.on_next,
                  font=("Arial", 12), width=12).pack(side=tk.LEFT, padx=5)
        tk.Button(button_row, text="取消",
                  command=self.on_cancel,
                  font=("Arial", 12), width=10).pack(side=tk.LEFT, padx=5)

    def on_confirm(self):
        selection = self.btn_listbox.curselection()
        button_index = selection[0] if selection else 0
        self.dialog.destroy()
        if self.callback:
            self.callback(True, button_index)

    def on_next(self):
        self.dialog.destroy()
        if self.callback:
            self.callback(False, -1)

    def on_cancel(self):
        self.dialog.destroy()
        if self.callback:
            self.callback(False, -2)
