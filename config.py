#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
配置文件
"""

# Chrome调试端口
CHROME_DEBUG_PORT = "9222"

# Chrome路径
CHROME_PATH = r"C:\Program Files\Google\Chrome\Application\chrome.exe"

# 课程分类映射（备用）
COURSE_CATEGORIES = {
    "主修课程": "tab_kklx_01",
    "交叉课程": "tab_kklx_69",
    "任选课程": "tab_kklx_30",
    "民族生课程": "tab_kklx_71",
    "留学生及港澳台生": "tab_kklx_72",
    "板块课(大学生心理健康)": "tab_kklx_06_心理健康",
    "板块课(综合英语)": "tab_kklx_06_综合英语",
    "板块课(体育（2）)": "tab_kklx_06_体育2",
    "板块课(体育（4）)": "tab_kklx_06_体育4",
    "通识课": "tab_kklx_10",
    "重修课程": "tab_kklx_08",
    "公共选修课": "tab_kklx_11",
}

# 智能等待超时时间（秒）
WAIT_TIMEOUT = 10
POPUP_WAIT_TIMEOUT = 3
