#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
弹窗处理
"""

import time
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException


def handle_popup(driver):
    """
    处理选课后的弹窗

    Args:
        driver: WebDriver实例

    Returns:
        tuple: (status, message)
        status: 'success', 'conflict', 'full', 'cancel', 'retry', 'error'
    """
    try:
        print("  [弹窗] 等待弹窗出现...")
        time.sleep(1.5)  # 等待弹窗出现

        # 检查各种弹窗类型
        popup_found = False
        popup_text = ""
        popup_element = None

        # 方法1: Bootbox弹窗
        try:
            bootbox = WebDriverWait(driver, 3).until(
                EC.presence_of_element_located((By.CLASS_NAME, "bootbox"))
            )
            popup_found = True
            popup_element = bootbox
            try:
                popup_text = bootbox.find_element(By.CLASS_NAME, "bootbox-body").text
            except:
                popup_text = bootbox.text
            print(f"  [弹窗] 检测到Bootbox弹窗: {popup_text}")
        except TimeoutException:
            print("  [弹窗] 未检测到Bootbox弹窗")
        except Exception as e:
            print(f"  [弹窗] Bootbox检测异常: {e}")

        # 方法2: Bootstrap modal弹窗
        if not popup_found:
            try:
                modal = WebDriverWait(driver, 3).until(
                    EC.presence_of_element_located((By.CLASS_NAME, "modal"))
                )
                popup_found = True
                popup_element = modal
                try:
                    popup_text = modal.find_element(By.CLASS_NAME, "modal-body").text
                except:
                    popup_text = modal.text
                print(f"  [弹窗] 检测到Bootstrap Modal弹窗: {popup_text}")
            except TimeoutException:
                print("  [弹窗] 未检测到Bootstrap Modal弹窗")
            except Exception as e:
                print(f"  [弹窗] Modal检测异常: {e}")

        # 方法3: 查找所有包含"警告"或"提示"的元素
        if not popup_found:
            try:
                warnings = driver.find_elements(By.XPATH,
                    "//*[contains(text(), '警告') or contains(text(), '提示') or contains(text(), '确认')]")
                for warning in warnings:
                    if warning.is_displayed():
                        popup_found = True
                        popup_element = warning
                        popup_text = warning.text
                        print(f"  [弹窗] 检测到警告/提示元素: {popup_text}")
                        break
            except Exception as e:
                print(f"  [弹窗] 警告检测异常: {e}")

        # 方法4: 查找所有modal类
        if not popup_found:
            try:
                modals = driver.find_elements(By.XPATH, "//*[contains(@class, 'modal')]")
                for modal in modals:
                    if modal.is_displayed():
                        popup_found = True
                        popup_element = modal
                        popup_text = modal.text
                        print(f"  [弹窗] 检测到Modal类元素: {popup_text}")
                        break
            except Exception as e:
                print(f"  [弹窗] Modal类检测异常: {e}")

        if popup_found and popup_element:
            # 打印所有按钮
            try:
                buttons = popup_element.find_elements(By.XPATH, ".//button")
                print(f"  [弹窗] 弹窗中有 {len(buttons)} 个按钮:")
                for i, btn in enumerate(buttons):
                    print(f"  [弹窗]   按钮{i+1}: '{btn.text}'")
            except Exception as e:
                print(f"  [弹窗] 获取弹窗按钮失败: {e}")

            # 根据弹窗内容判断类型
            if "冲突" in popup_text:
                print("  [弹窗] 识别为冲突弹窗")
                _click_popup_button(popup_element, "确定")
                time.sleep(0.5)
                return "conflict", "选课冲突！所选教学班的上课时间与其他教学班有冲突。"

            # 情况2: 课程已满
            elif "已无余量" in popup_text or ("已满" in popup_text and "退课" not in popup_text) or ("不可选" in popup_text and "退课" not in popup_text):
                print("  [弹窗] 识别为已满弹窗")
                _click_popup_button(popup_element, "确定")
                time.sleep(0.5)
                return "full", "课程已满，继续尝试..."

            # 情况3: 退课确认
            elif "退掉该课程" in popup_text or "退课" in popup_text:
                print("  [弹窗] 识别为退课确认弹窗")
                _click_popup_button(popup_element, "取消")
                time.sleep(0.5)
                return "error", "错误：出现了退课确认弹窗。"

            # 情况4: 选课成功
            elif "成功" in popup_text or "选上" in popup_text:
                print("  [弹窗] 识别为选课成功弹窗")
                _click_popup_button(popup_element, "确定")
                time.sleep(0.5)
                return "success", "选课成功！"

            # 其他弹窗
            else:
                print(f"  [弹窗] 识别为其他弹窗: {popup_text}")
                # 尝试点击"确定"
                if _click_popup_button(popup_element, "确定"):
                    time.sleep(0.5)
                    return "retry", f"收到提示: {popup_text}"

        print("  [弹窗] 未检测到弹窗，继续尝试...")
        return "retry", "未检测到弹窗，继续尝试..."

    except Exception as e:
        print(f"  [弹窗] 处理弹窗出错: {e}")
        return "error", f"处理弹窗出错: {str(e)}"


def _click_popup_button(popup_element, button_text):
    """
    从弹窗中查找并点击按钮

    Args:
        popup_element: 弹窗元素
        button_text: 按钮文字

    Returns:
        bool: 是否点击成功
    """
    try:
        buttons = popup_element.find_elements(By.XPATH, ".//button")
        print(f"  [弹窗] 弹窗中有 {len(buttons)} 个按钮")

        # 逐个查找并点击
        matched_buttons = []
        for i, btn in enumerate(buttons):
            # 去除所有空格和换行符
            btn_text_clean = btn.text.replace(" ", "").replace("\n", "").replace("\r", "").replace("\t", "")
            print(f"    [弹窗] 按钮{i+1}: '{btn.text}'")
            print(f"      [弹窗] 清理后文本: '{btn_text_clean}'")
            print(f"      [弹窗] 目标匹配: '{button_text}'")
            print(f"      [弹窗] 匹配结果: {button_text in btn_text_clean}")

            if button_text in btn_text_clean and btn.is_displayed() and btn.is_enabled():
                print(f"      [弹窗] -> 匹配！点击")
                matched_buttons.append(btn)

        # 检查是否找到匹配的按钮
        if matched_buttons:
            clicked_btn = matched_buttons[0]  # 点击第一个匹配的按钮
            clicked_btn.click()
            time.sleep(0.5)
            return True
        else:
            print("    [弹窗] 未找到匹配的按钮")
            return False

    except Exception as e:
        print(f"  [弹窗] 从弹窗点击按钮失败: {e}")
        return False
