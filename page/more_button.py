#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
"查看更多"按钮处理
"""

from selenium.webdriver.common.by import By


def find_more_button(driver):
    """
    查找"查看更多"按钮

    Args:
        driver: WebDriver实例

    Returns:
        WebElement 或 None
    """
    try:
        # 正确的按钮文本是"[点此查看更多]"
        possible_texts = [
            "[点此查看更多]",
            "点此查看更多",
            "[查看更多]",
            "查看更多",
        ]

        for text in possible_texts:
            try:
                # 方式1: 精确匹配
                button = driver.find_element(By.XPATH, f"//*[text()='{text}']")
                if button and button.is_displayed() and button.is_enabled():
                    print(f"  [更多] 找到按钮: '{text}'")
                    return button
            except:
                try:
                    # 方式2: 包含匹配
                    button = driver.find_element(By.XPATH, f"//*[contains(text(), '{text}')]")
                    if button and button.is_displayed() and button.is_enabled():
                        print(f"  [更多] 找到按钮（包含）: '{text}'")
                        return button
                except:
                    pass

        # 尝试通过class或其他属性查找（备用）
        try:
            elements = driver.find_elements(By.XPATH,
                "//*[contains(text(), '点此查看更多') or contains(text(), '查看更多')]")
            for elem in elements:
                if elem.is_displayed() and elem.is_enabled():
                    print(f"  [更多] 找到元素: '{elem.text}'")
                    return elem
        except Exception as e:
            print(f"  [更多] 备用查找失败: {e}")
            pass

        return None
    except Exception as e:
        print(f"  [更多] 查找'查看更多'按钮失败: {e}")
        return None


def click_more_button(driver, more_button, wait_callback=None):
    """
    点击"查看更多"按钮

    Args:
        driver: WebDriver实例
        more_button: 按钮元素
        wait_callback: 点击后的等待回调函数
    """
    if more_button:
        driver.execute_script("arguments[0].click();", more_button)
        print("  [更多] 已点击'查看更多'")
        if wait_callback:
            wait_callback()
