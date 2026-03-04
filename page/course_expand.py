#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
课程展开/折叠操作
"""

import time
from selenium.webdriver.common.by import By

from models import CourseInfo


def expand_course(driver, course):
    """
    展开课程详情

    Args:
        driver: WebDriver实例
        course: CourseInfo对象

    Returns:
        bool: 是否展开成功
    """
    if not course.header_element:
        return False

    print(f"  [展开] 展开课程: {course.name}")

    try:
        # 查找展开/折叠图标
        expand_icons = course.header_element.find_elements(By.XPATH,
            ".//*[contains(@class, 'glyphicon-chevron-right') or "
            "contains(@class, 'glyphicon-plus') or "
            "contains(@class, 'glyphicon-arrow-right') or "
            "contains(@class, 'glyphicon-circle-plus') or "
            "contains(@class, 'fa-plus') or "
            "contains(@class, 'expand')]")

        if expand_icons:
            # 使用JavaScript点击
            driver.execute_script("arguments[0].click();", expand_icons[0])
            time.sleep(1)
            course.is_expanded = True
            print("  [展开] 已展开课程")
            return True

        # 备用：尝试直接点击标题栏
        driver.execute_script("arguments[0].click();", course.header_element)
        time.sleep(1)
        course.is_expanded = True
        print("  [展开] 已点击标题栏展开")
        return True

    except Exception as e:
        print(f"  [展开] 展开课程失败: {e}")
        return False
