#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
智能等待工具
"""

from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException


def wait_for_element(driver, by, locator, timeout=10):
    """
    智能等待单个元素出现

    Args:
        driver: WebDriver实例
        by: By 类型
        locator: 定位器
        timeout: 超时时间（秒）

    Returns:
        WebElement 或 None
    """
    try:
        element = WebDriverWait(driver, timeout).until(
            EC.presence_of_element_located((by, locator))
        )
        print(f"  [等待] 成功: {by}={locator}")
        return element
    except TimeoutException:
        print(f"  [等待] 超时: {by}={locator}")
        return None


def wait_for_elements(driver, by, locator, timeout=10, min_count=1):
    """
    智能等待元素列表出现

    Args:
        driver: WebDriver实例
        by: By 类型
        locator: 定位器
        timeout: 超时时间（秒）
        min_count: 最小元素数量

    Returns:
        bool: 是否找到足够数量的元素
    """
    try:
        WebDriverWait(driver, timeout).until(
            lambda d: len(d.find_elements(by, locator)) >= min_count
        )
        print(f"  [等待] 成功: {by}={locator}, 至少{min_count}个")
        return True
    except TimeoutException:
        print(f"  [等待] 超时: {by}={locator}, 至少{min_count}个")
        return False


def wait_for_visible(driver, by, locator, timeout=10):
    """
    等待元素可见

    Args:
        driver: WebDriver实例
        by: By 类型
        locator: 定位器
        timeout: 超时时间（秒）

    Returns:
        WebElement 或 None
    """
    try:
        element = WebDriverWait(driver, timeout).until(
            EC.visibility_of_element_located((by, locator))
        )
        print(f"  [等待] 元素可见: {by}={locator}")
        return element
    except TimeoutException:
        print(f"  [等待] 等待可见超时: {by}={locator}")
        return None
