#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
课程分类操作
"""

from selenium.webdriver.common.by import By
from selenium.common.exceptions import TimeoutException

from driver.wait import wait_for_elements


def get_course_categories(driver):
    """
    获取页面上所有课程分类

    Args:
        driver: WebDriver实例

    Returns:
        list: 课程分类列表，每个元素包含 name 和 id
    """
    categories = []
    try:
        # 查找所有包含课程分类的Tab
        tabs = driver.find_elements(By.XPATH, "//a[contains(@onclick, 'queryCourse')]")
        print(f"  [分类] 找到 {len(tabs)} 个课程分类Tab")

        for tab in tabs:
            try:
                category_name = tab.text.strip()
                if category_name:
                    # 获取Tab的ID
                    tab_id = tab.get_attribute("id")
                    categories.append({
                        "name": category_name,
                        "id": tab_id
                    })
                    print(f"    [分类] 分类: {category_name} (ID: {tab_id})")
            except Exception as e:
                print(f"    [分类] 解析失败: {e}")
                pass

        return categories
    except Exception as e:
        print(f"  [分类] 获取失败: {e}")
        return categories


def click_course_category(driver, category_name):
    """
    点击课程分类Tab

    Args:
        driver: WebDriver实例
        category_name: 课程分类名称

    Returns:
        bool: 是否点击成功
    """
    try:
        print(f"  [分类] 点击课程分类: {category_name}")

        # 查找包含指定文字的Tab
        tabs = driver.find_elements(By.XPATH, "//a[contains(@onclick, 'queryCourse')]")
        print(f"  [分类] 找到 {len(tabs)} 个分类Tab")

        for i, tab in enumerate(tabs):
            print(f"  [分类] Tab {i}: {tab.text}")
            if category_name in tab.text:
                # 使用JavaScript点击
                driver.execute_script("arguments[0].click();", tab)
                print(f"  [分类] 已点击: {tab.text}")

                # 智能等待：等待课程列表出现
                print("  [分类] 等待课程列表加载...")
                wait_for_elements(
                    driver,
                    By.XPATH,
                    "//*[contains(., '学分') and contains(., '状态')]",
                    timeout=10,
                    min_count=1
                )
                return True

        print(f"  [分类] 未找到分类: {category_name}")
        return False
    except Exception as e:
        print(f"  [分类] 点击课程分类失败: {e}")
        return False
