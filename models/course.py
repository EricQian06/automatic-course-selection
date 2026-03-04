#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
课程数据模型
"""


class CourseInfo:
    """课程信息类"""
    def __init__(self):
        self.header_element = None      # 课程标题栏元素（浅蓝色框框）
        self.details_element = None     # 课程详情区域
        self.code = ""
        self.name = ""
        self.credits = ""
        self.teacher = ""
        self.time = ""
        self.location = ""
        self.capacity = ""
        self.status = ""
        self.is_expanded = False         # 是否已展开
        self.select_buttons = []         # 该课程的所有选课按钮

    def to_display_text(self):
        """返回用于显示的文本"""
        lines = []
        if self.code:
            lines.append(f"课程代码: {self.code}")
        if self.name:
            lines.append(f"课程名称: {self.name}")
        if self.credits:
            lines.append(f"学分: {self.credits}")
        if self.teacher:
            lines.append(f"教师: {self.teacher}")
        if self.time:
            lines.append(f"时间: {self.time}")
        if self.location:
            lines.append(f"地点: {self.location}")
        if self.capacity:
            lines.append(f"容量: {self.capacity}")
        if self.status:
            lines.append(f"状态: {self.status}")
        return "\n".join(lines) if lines else "未解析到课程信息"

    def __str__(self):
        return f"({self.code}) {self.name}" if self.code else self.name
