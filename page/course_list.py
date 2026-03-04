#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
课程列表获取和解析
"""

import re
from selenium.webdriver.common.by import By

from driver.wait import wait_for_elements
from models import CourseInfo


def get_all_courses_on_page(driver):
    """
    获取当前页面的所有课程（使用智能等待）

    Args:
        driver: WebDriver实例

    Returns:
        list: CourseInfo对象列表
    """
    courses = []

    try:
        # 智能等待：等待课程元素出现
        print("  [列表] 等待课程列表加载...")
        wait_for_elements(
            driver,
            By.XPATH,
            "//*[contains(., '学分') and contains(., '状态')]",
            timeout=10,
            min_count=1
        )

        # 查找所有课程标题栏（浅蓝色框框）
        course_elements = []

        # 尝试多种XPath
        xpath_patterns = [
            # 查找包含括号和学分的div
            "//div[contains(., '(') and contains(., '学分') and contains(., '状态')]",
            # 查找包含这些关键词的任何元素
            "//*[contains(text(), '(') and contains(text(), '学分')]",
            # 查找panel开头的div
            "//div[contains(@class, 'panel')]",
            # 查找所有包含'学分'的元素
            "//*[contains(text(), '学分')]",
        ]

        for pattern in xpath_patterns:
            try:
                elements = driver.find_elements(By.XPATH, pattern)
                if elements:
                    course_elements = elements
                    print(f"  [列表] 使用XPath找到 {len(elements)} 个元素: {pattern[:50]}...")
                    for i, elem in enumerate(elements[:3]):  # 只打印前3个
                        print(f"  [列表]   元素{i+1} text: {elem.text[:100]}")
                    break
            except Exception as e:
                print(f"  [列表] XPath尝试失败: {e}")
                pass

        # 解析每个课程元素
        for elem in course_elements:
            try:
                course = _parse_course_element(elem)
                if course.code or course.name:
                    courses.append(course)
                    print(f"  [列表] 解析到课程: ({course.code}) {course.name}")
            except Exception as e:
                print(f"  [列表] 解析课程元素失败: {e}")
                continue

        print(f"  [列表] 总共找到 {len(courses)} 个课程")
        return courses

    except Exception as e:
        print(f"  [列表] 获取课程列表失败: {e}")
        return courses


def _parse_course_element(elem):
    """
    解析课程元素

    Args:
        elem: WebElement

    Returns:
        CourseInfo 对象
    """
    text = elem.text

    # 跳过不包含课程信息的元素
    if not text or len(text) < 10:
        return CourseInfo()

    # 检查是否看起来像课程
    if '(' not in text or '学分' not in text:
        return CourseInfo()

    course = CourseInfo()
    course.header_element = elem

    # 解析课程信息
    lines = [line.strip() for line in text.split('\n') if line.strip()]

    for line in lines:
        # 解析课程代码
        code_match = re.search(r'\(([A-Z0-9]+)\)', line)
        if code_match:
            course.code = code_match.group(1)

        # 解析学分
        credit_match = re.search(r'(\d+\.\d+)\s*学分', line)
        if credit_match:
            course.credits = credit_match.group(1)

        # 解析状态
        if '状态:' in line:
            parts = line.split('状态:')
            if len(parts) > 1:
                course.status = parts[1].strip()

        # 解析教学班个数
        if '教学班个数:' in line:
            parts = line.split('教学班个数:')
            if len(parts) > 1:
                course.capacity = f"教学班: {parts[1].strip()}"

    # 提取课程名称
    # 课程名称通常在课程代码和"学分"之间的文本
    # 方法1: 先组合所有文本，然后移除已知部分
    full_text = " ".join(lines)
    full_text = full_text.replace("  ", " ")  # 规范化空格

    # 移除课程代码部分 "(ART1011)"
    for code_match in re.finditer(r'\([A-Z0-9]+[A-Z0-9]*\)', full_text):
        full_text = full_text.replace(code_match.group(0), "", 1)  # 只替换第一个

    # 移除学分、教学班、状态等关键词后的内容
    for keyword in [" -", "学分", "教学班个数", "状态:", "未选", "已选", "重修"]:
        pos = full_text.find(keyword)
        if pos != -1:
            full_text = full_text[:pos].strip()

    # 去除括号
    full_text = full_text.replace("(", "").replace(")", "")

    # 如果还有内容，作为课程名称
    if len(full_text) > 3:
        course.name = full_text.strip()
        print(f"  [列表] 提取课程名称: {course.name}")

    return course
