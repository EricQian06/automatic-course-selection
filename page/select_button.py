#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
选课按钮查找
"""

import time
from selenium.webdriver.common.by import By

from models import CourseInfo
from .course_expand import expand_course


def find_select_buttons(driver, course):
    """
    查找课程的所有选课按钮（只在该课程展开的区域内查找）

    Args:
        driver: WebDriver实例
        course: CourseInfo对象

    Returns:
        list: 选课按钮列表
    """
    buttons = []

    try:
        # 如果课程未展开，先展开
        if not course.is_expanded:
            expand_course(driver, course)

        # 等待详情加载
        time.sleep(0.5)

        # 查找选课按钮 - 必须在该课程展开的区域内查找
        try:
            # 方法1: 从课程header元素开始查找，获取其兄弟元素中的按钮
            # 这确保只在该课程的展开区域内查找
            if course.header_element:
                # 获取课程所在的panel
                panel = course.header_element.find_element(By.XPATH, "./ancestor::*[contains(@class, 'panel')]")
                # 在panel中查找"选课"按钮
                buttons = panel.find_elements(By.XPATH, ".//button[contains(text(), '选课') and not(contains(text(), '退选'))]")
                print(f"  [按钮] 在课程区域找到 {len(buttons)} 个选课按钮")
                return buttons
        except Exception as e:
            print(f"  [按钮] 方法1查找失败: {e}")

        # 方法2: 尝试使用following-sibling查找
        try:
            if course.header_element:
                # 查找header后面的元素（通常是展开的课程详情区域）
                following = course.header_element.find_elements(By.XPATH, "./following-sibling::*")
                for elem in following:
                    try:
                        # 在这些元素中查找"选课"按钮
                        elem_buttons = elem.find_elements(By.XPATH, ".//button[contains(text(), '选课') and not(contains(text(), '退选'))]")
                        if elem_buttons:
                            buttons.extend(elem_buttons)
                            print(f"  [按钮] 在兄弟元素中找到 {len(elem_buttons)} 个选课按钮")
                    except:
                        pass
                if buttons:
                    return buttons
        except Exception as e:
            print(f"  [按钮] 方法2查找失败: {e}")

        return buttons

    except Exception as e:
        print(f"  [按钮] 查找选课按钮失败: {e}")
        return buttons


def click_select_button(driver, button):
    """
    点击选课按钮

    Args:
        driver: WebDriver实例
        button: 选课按钮元素

    Returns:
        bool: 是否点击成功
    """
    try:
        # 滚动到按钮可见
        driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", button)
        time.sleep(0.1)  # 缩短等待时间

        # 使用JavaScript点击
        driver.execute_script("arguments[0].click();", button)
        time.sleep(0.1)  # 缩短等待时间
        print("  [按钮] 已点击选课按钮")
        return True
    except Exception as e:
        print(f"  [按钮] 点击选课按钮失败: {e}")
        return False
