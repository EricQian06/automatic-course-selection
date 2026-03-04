#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
主窗口 - 优化版
"""

import tkinter as tk
from tkinter import messagebox, ttk
import threading
import time

from driver import ChromeDriver
from selector import CourseSelector
from config import COURSE_CATEGORIES
from gui import Logger, CategorySelectionDialog, CourseConfirmDialog, CourseSearchDialog


class MainWindow:
    """主窗口类 - 现代化UI设计"""

    def __init__(self, root):
        self.root = root
        self.root.title("🎓 自动选课工具 V6")
        self.root.geometry("850x750")
        self.root.configure(bg="#f5f5f5")

        # 设置窗口最小尺寸
        self.root.minsize(800, 700)

        self.driver_manager = ChromeDriver()
        self.selector = CourseSelector()
        self.running_thread = None

        self.current_courses = []
        self.target_url = ""
        self.selected_category = ""
        self.course_keyword = ""

        # 创建自定义样式
        self.setup_styles()
        self.create_widgets()

    def setup_styles(self):
        """设置自定义样式"""
        style = ttk.Style()
        style.theme_use('clam')

        # 定义颜色
        self.colors = {
            'primary': '#2196F3',
            'success': '#4CAF50',
            'danger': '#f44336',
            'warning': '#FF9800',
            'bg': '#f5f5f5',
            'card': '#ffffff',
            'text': '#333333',
            'text_light': '#666666'
        }

        # 按钮样式
        style.configure('Primary.TButton',
                       background=self.colors['primary'],
                       foreground='white',
                       font=('Microsoft YaHei', 11),
                       padding=10)

        style.configure('Success.TButton',
                       background=self.colors['success'],
                       foreground='white',
                       font=('Microsoft YaHei', 11),
                       padding=10)

        style.configure('Danger.TButton',
                       background=self.colors['danger'],
                       foreground='white',
                       font=('Microsoft YaHei', 11),
                       padding=10)

        # 框架样式
        style.configure('Card.TFrame', background=self.colors['card'])
        style.configure('Header.TFrame', background=self.colors['primary'])

    def create_widgets(self):
        """创建现代化UI组件"""
        # 主容器
        main_container = tk.Frame(self.root, bg="#f5f5f5")
        main_container.pack(fill=tk.BOTH, expand=True, padx=15, pady=15)

        # ===== 顶部标题栏 =====
        header_frame = tk.Frame(main_container, bg="#2196F3", padx=20, pady=15)
        header_frame.pack(fill=tk.X, pady=(0, 15))

        tk.Label(header_frame, text="🎓 自动选课工具 V6",
                font=("Microsoft YaHei", 18, "bold"),
                bg="#2196F3", fg="white").pack(anchor=tk.W)

        tk.Label(header_frame, text="智能选课助手 - 让选课更简单",
                font=("Microsoft YaHei", 10),
                bg="#2196F3", fg="#E3F2FD").pack(anchor=tk.W, pady=(5, 0))

        # ===== 左侧配置区域 =====
        left_panel = tk.Frame(main_container, bg="#f5f5f5")
        left_panel.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=(0, 10))

        # --- URL输入卡片 ---
        url_card = self.create_card(left_panel, "🔗 选课页面设置")

        tk.Label(url_card, text="选课页面URL:",
                font=("Microsoft YaHei", 10, "bold"),
                bg="white", fg="#333").pack(anchor=tk.W, pady=(0, 5))

        self.url_var = tk.StringVar()
        self.url_entry = tk.Entry(url_card, textvariable=self.url_var,
                                  font=("Microsoft YaHei", 10),
                                  relief="solid", bd=1,
                                  highlightthickness=1,
                                  highlightcolor="#2196F3")
        self.url_entry.pack(fill=tk.X, pady=5, ipady=5)

        tk.Label(url_card, text="提示: 请填写完整的选课系统页面地址",
                font=("Microsoft YaHei", 9),
                bg="white", fg="#999").pack(anchor=tk.W)

        # --- 浏览器模式卡片 ---
        mode_card = self.create_card(left_panel, "🌐 浏览器模式")

        self.browser_mode_var = tk.IntVar(value=1)

        mode_frame = tk.Frame(mode_card, bg="white")
        mode_frame.pack(fill=tk.X, pady=5)

        # 模式1：连接已有浏览器
        mode1_frame = tk.Frame(mode_frame, bg="white", pady=5)
        mode1_frame.pack(fill=tk.X)

        tk.Radiobutton(mode1_frame, text="",
                       variable=self.browser_mode_var, value=1,
                       bg="white").pack(side=tk.LEFT)

        mode1_info = tk.Frame(mode1_frame, bg="white")
        mode1_info.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=5)

        tk.Label(mode1_info, text="连接已打开的Chrome (推荐)",
                font=("Microsoft YaHei", 10, "bold"),
                bg="white", fg="#2196F3").pack(anchor=tk.W)

        tk.Label(mode1_info, text="适用于已登录状态，响应更快",
                font=("Microsoft YaHei", 9),
                bg="white", fg="#666").pack(anchor=tk.W)

        # 模式2：启动新浏览器
        mode2_frame = tk.Frame(mode_frame, bg="white", pady=5)
        mode2_frame.pack(fill=tk.X)

        tk.Radiobutton(mode2_frame, text="",
                       variable=self.browser_mode_var, value=0,
                       bg="white").pack(side=tk.LEFT)

        mode2_info = tk.Frame(mode2_frame, bg="white")
        mode2_info.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=5)

        tk.Label(mode2_info, text="启动新的Chrome浏览器",
                font=("Microsoft YaHei", 10, "bold"),
                bg="white", fg="#4CAF50").pack(anchor=tk.W)

        tk.Label(mode2_info, text="自动打开新窗口，支持自动等待登录",
                font=("Microsoft YaHei", 9),
                bg="white", fg="#666").pack(anchor=tk.W)

        # --- 课程信息卡片（显示区域）---
        self.course_card = self.create_card(left_panel, "📚 目标课程")

        self.course_status_label = tk.Label(self.course_card,
                                            text="尚未选择课程",
                                            font=("Microsoft YaHei", 11),
                                            bg="white", fg="#999")
        self.course_status_label.pack(pady=20)

        self.course_detail_label = tk.Label(self.course_card,
                                            text='点击"搜索课程"按钮开始选择',
                                            font=("Microsoft YaHei", 9),
                                            bg="white", fg="#666")
        self.course_detail_label.pack()

        # --- 操作按钮区域 ---
        button_frame = tk.Frame(left_panel, bg="#f5f5f5", pady=15)
        button_frame.pack(fill=tk.X)

        self.search_btn = tk.Button(button_frame, text="🔍 搜索课程",
                                    command=self.search_courses,
                                    bg="#2196F3", fg="white",
                                    font=("Microsoft YaHei", 11, "bold"),
                                    relief="flat", cursor="hand2",
                                    padx=20, pady=10)
        self.search_btn.pack(side=tk.LEFT, padx=5)

        self.start_btn = tk.Button(button_frame, text="▶ 开始选课",
                                   command=self.start_selection,
                                   bg="#4CAF50", fg="white",
                                   font=("Microsoft YaHei", 11, "bold"),
                                   relief="flat", cursor="hand2",
                                   padx=20, pady=10,
                                   state=tk.DISABLED)
        self.start_btn.pack(side=tk.LEFT, padx=5)

        self.stop_btn = tk.Button(button_frame, text="⏹ 停止",
                                  command=self.stop_selection,
                                  bg="#f44336", fg="white",
                                  font=("Microsoft YaHei", 11, "bold"),
                                  relief="flat", cursor="hand2",
                                  padx=20, pady=10,
                                  state=tk.DISABLED)
        self.stop_btn.pack(side=tk.LEFT, padx=5)

        # ===== 右侧日志区域 =====
        right_panel = tk.Frame(main_container, bg="#f5f5f5", width=400)
        right_panel.pack(side=tk.RIGHT, fill=tk.BOTH)
        right_panel.pack_propagate(False)

        log_card = tk.Frame(right_panel, bg="white", relief="solid", bd=1)
        log_card.pack(fill=tk.BOTH, expand=True)

        # 日志标题栏
        log_header = tk.Frame(log_card, bg="#f5f5f5", padx=10, pady=8)
        log_header.pack(fill=tk.X)

        tk.Label(log_header, text="📋 运行日志",
                font=("Microsoft YaHei", 10, "bold"),
                bg="#f5f5f5", fg="#333").pack(side=tk.LEFT)

        tk.Button(log_header, text="清空", command=self.clear_log,
                  font=("Microsoft YaHei", 9),
                  bg="#f5f5f5", relief="flat", cursor="hand2").pack(side=tk.RIGHT)

        # 日志内容区域
        log_content = tk.Frame(log_card, bg="white")
        log_content.pack(fill=tk.BOTH, expand=True, padx=5, pady=5)

        self.log_text = tk.Text(log_content, font=("Consolas", 9),
                               height=15, wrap=tk.WORD,
                               relief="flat", bg="white")
        self.log_scrollbar = tk.Scrollbar(log_content,
                                          command=self.log_text.yview)
        self.log_text.configure(yscrollcommand=self.log_scrollbar.set)

        self.log_text.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        self.log_scrollbar.pack(side=tk.RIGHT, fill=tk.Y)

        # ===== 底部说明区域 =====
        info_frame = tk.Frame(main_container, bg="#E3F2FD", padx=15, pady=10,
                              relief="solid", bd=1)
        info_frame.pack(fill=tk.X, pady=(15, 0))

        tk.Label(info_frame, text="💡 使用说明",
                font=("Microsoft YaHei", 10, "bold"),
                bg="#E3F2FD", fg="#1976D2").pack(anchor=tk.W)

        info_text = ('1. 连接已打开的Chrome: 先执行 chrome.exe --remote-debugging-port=9222，然后登录选课系统\n'
                    '2. 启动新的Chrome: 程序会自动打开浏览器，请在新窗口中登录，程序会自动等待\n'
                    '3. 输入选课页面URL后，点击"搜索课程"，程序会自动检测课程分类并让您选择目标课程')

        tk.Label(info_frame, text=info_text,
                font=("Microsoft YaHei", 9),
                bg="#E3F2FD", fg="#333",
                justify=tk.LEFT).pack(anchor=tk.W, pady=(5, 0))

    def create_card(self, parent, title):
        """创建卡片式框架"""
        card = tk.Frame(parent, bg="white", relief="solid", bd=1, padx=15, pady=12)
        card.pack(fill=tk.X, pady=8)

        tk.Label(card, text=title,
                font=("Microsoft YaHei", 11, "bold"),
                bg="white", fg="#333").pack(anchor=tk.W, pady=(0, 10))

        return card

    def search_courses(self):
        """搜索课程 - 新流程"""
        url = self.url_var.get().strip()

        # URL必填
        if not url:
            messagebox.showwarning("提示", "请输入选课页面URL")
            return

        self.target_url = url
        self.logger.update("正在初始化浏览器...", "retry")

        # 获取选择的浏览器模式
        use_existing = self.browser_mode_var.get() == 1

        # 初始化浏览器
        try:
            if use_existing:
                try:
                    self.driver_manager.connect_to_existing()
                    self.driver_manager.navigate(self.target_url)
                    self.logger.update("已连接到Chrome浏览器", "success")
                    # 直接获取课程分类并显示选择对话框
                    self._show_course_search_dialog()
                except Exception as e:
                    # 连接失败，询问是否自动启动Chrome
                    self.logger.update("未检测到调试模式的Chrome", "error")
                    if messagebox.askyesno("Chrome未启动",
                        '未检测到以调试模式运行的Chrome浏览器。\n\n'
                        '是否让程序自动启动Chrome？\n\n'
                        '选择"是"：程序将自动启动Chrome并开启调试端口\n'
                        '选择"否"：请手动运行以下命令后重试：\n'
                        'chrome.exe --remote-debugging-port=9222'):
                        # 自动切换到新模式并启动
                        self.browser_mode_var.set(0)
                        self._launch_new_and_wait()
                    else:
                        return
            else:
                self._launch_new_and_wait()

        except Exception as e:
            self.logger.update(f"浏览器初始化失败: {e}", "error")
            messagebox.showerror("错误", f"无法连接到浏览器\n\n{e}")
            return

    def _launch_new_and_wait(self):
        """启动新浏览器并等待登录"""
        try:
            self.driver_manager.launch_new()
            self.driver_manager.navigate(self.target_url)
            self.logger.update("已启动新浏览器，等待用户登录...", "retry")
            # 在新线程中等待登录完成
            threading.Thread(target=self._wait_for_login, daemon=True).start()
        except Exception as e:
            self.logger.update(f"启动浏览器失败: {e}", "error")
            messagebox.showerror("错误", f"无法启动Chrome浏览器\n\n{e}")

    def _wait_for_login(self):
        """等待用户登录完成 - 检测页面内容"""
        max_wait_time = 300  # 最多等待5分钟
        check_interval = 3   # 每3秒检查一次
        elapsed = 0

        self.logger.update("等待用户登录选课系统...", "retry")

        while elapsed < max_wait_time:
            try:
                # 尝试获取课程分类来检测是否已登录
                from page.category import get_course_categories
                categories = get_course_categories(self.driver_manager.driver)

                if categories and len(categories) > 0:
                    self.logger.update(f"检测到登录成功，获取到 {len(categories)} 个课程分类", "success")
                    # 在主线程中显示搜索对话框
                    self.root.after(0, self._show_course_search_dialog)
                    return
            except Exception:
                # 页面内容未加载完成，继续等待
                pass

            time.sleep(check_interval)
            elapsed += check_interval

            if elapsed % 30 == 0:  # 每30秒提示一次
                self.logger.update(f"等待登录中... 已等待 {elapsed//60} 分钟", "retry")

        # 超时
        self.logger.update("等待登录超时，请检查页面是否正确加载", "error")
        self.root.after(0, lambda: messagebox.showwarning("提示", '等待登录超时，请手动点击"搜索课程"重试'))

    def _show_course_search_dialog(self):
        """显示课程搜索对话框（获取分类和课程名称）"""
        try:
            # 获取课程分类
            from page.category import get_course_categories
            categories = get_course_categories(self.driver_manager.driver)
            self.logger.update(f"成功获取 {len(categories)} 个课程分类", "success")
        except Exception as e:
            self.logger.update(f"获取课程分类失败: {e}", "error")
            categories = []

        # 显示搜索对话框
        CourseSearchDialog(self.root, categories, self._on_search_params_confirmed)

    def _on_search_params_confirmed(self, category, keyword):
        """搜索参数确认回调"""
        if not keyword:
            self.logger.update("未输入课程名称，取消搜索", "error")
            return

        self.selected_category = category
        self.course_keyword = keyword

        self.logger.update(f"开始搜索 - 分类: {category or '全部'}, 关键词: {keyword}", "retry")

        # 执行搜索
        try:
            courses = self.selector.search_courses(
                self.driver_manager.driver,
                keyword,
                category_name=category
            )

            if not courses:
                self.logger.update("未找到匹配的课程，请尝试不同的关键词", "error")
                messagebox.showwarning("提示", "未找到匹配的课程\n\n请尝试使用不同的关键词或选择不同的课程分类")
                return

            self.current_courses = courses
            self.logger.update(f"找到 {len(courses)} 个匹配的课程", "success")

            # 更新课程信息显示
            self._update_course_display(courses[0])

            # 显示第一个课程供确认
            self.show_course_for_confirmation(courses[0])

        except Exception as e:
            self.logger.update(f"搜索失败: {e}", "error")
            messagebox.showerror("错误", f"搜索课程时出错:\n{e}")

    def _update_course_display(self, course):
        """更新课程信息显示"""
        self.course_status_label.config(text=f"已选择: {course.name}", fg="#4CAF50")
        self.course_detail_label.config(
            text=f"代码: {course.code} | 分类: {self.selected_category or '未指定'}",
            fg="#666"
        )

    def show_course_for_confirmation(self, course):
        """显示课程供确认"""
        self.logger.update("正在获取课程详情...", "retry")

        from page.course_expand import expand_course
        from page.select_button import find_select_buttons

        expand_course(self.driver_manager.driver, course)
        buttons = find_select_buttons(self.driver_manager.driver, course)

        self.logger.update(f"课程 '{course.name}' 有 {len(buttons)} 个选课按钮", "retry")

        CourseConfirmDialog(self.root, self.driver_manager.driver, course, self.on_course_confirmed)

    def on_course_confirmed(self, confirmed, button_index):
        """课程确认回调"""
        if confirmed and button_index >= 0:
            course = self.current_courses[0]
            self.selector.confirmed_course = course
            self.selector.confirmed_button_index = button_index

            self.course_status_label.config(text=f"✓ 已确认: {course.name}", fg="#4CAF50")
            self.course_detail_label.config(text='准备就绪，点击"开始选课"按钮', fg="#2196F3")
            self.start_btn.config(state=tk.NORMAL)

            self.logger.update(f"已确认课程: {course.name}，可以开始选课", "success")
        else:
            self.logger.update("课程确认已取消", "error")

    def start_selection(self):
        """开始选课"""
        if not self.selector.confirmed_course:
            messagebox.showwarning("提示", "请先确认课程")
            return

        self.search_btn.config(state=tk.DISABLED)
        self.start_btn.config(state=tk.DISABLED)
        self.stop_btn.config(state=tk.NORMAL)

        self.logger.update("开始自动选课循环...", "retry")

        self.running_thread = threading.Thread(target=self.run_selection_loop)
        self.running_thread.daemon = True
        self.running_thread.start()

    def run_selection_loop(self):
        """选课循环"""
        try:
            success, message = self.selector.start_selection_loop(self.driver_manager.driver)

            if success:
                self.logger.update(message, "success")
                self.root.after(0, lambda: messagebox.showinfo("成功", message))
            else:
                self.logger.update(message, "conflict" if "冲突" in message else "error")
                if "冲突" in message:
                    self.root.after(0, lambda: messagebox.showwarning("冲突", message))

        except Exception as e:
            self.logger.update(f"错误: {str(e)}", "error")
        finally:
            self.root.after(0, self.finish_selection)

    def finish_selection(self):
        """选课结束"""
        self.search_btn.config(state=tk.NORMAL)
        self.start_btn.config(state=tk.NORMAL)
        self.stop_btn.config(state=tk.DISABLED)

    def stop_selection(self):
        """停止选课"""
        self.selector.stop()
        self.logger.update("正在停止...", "retry")

    def clear_log(self):
        """清空日志"""
        self.logger.clear()

    def close(self):
        """关闭浏览器连接"""
        self.selector.stop()
        self.driver_manager.close()

    def run(self):
        """运行GUI"""
        self.root.protocol("WM_DELETE_WINDOW", self.on_closing)
        self.root.mainloop()

    def on_closing(self):
        """关闭窗口"""
        self.close()
        self.root.destroy()

    @property
    def logger(self):
        """获取logger实例"""
        return Logger(self.log_text)
