#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
选课循环逻辑
"""

import time
from selenium.webdriver.common.by import By

from driver.wait import wait_for_elements
from page import (
    get_all_courses_on_page,
    find_select_buttons,
    click_select_button,
    handle_popup,
    find_more_button,
    click_more_button
)


class CourseSelector:
    """选课逻辑类"""

    def __init__(self):
        self.confirmed_course = None      # 确认要选的课程
        self.confirmed_button_index = 0  # 确认要点击的选课按钮索引
        self.running = False

    def search_courses(self, driver, keyword, category_name=None):
        """
        搜索课程（支持"查看更多"按钮）

        Args:
            driver: WebDriver实例
            keyword: 搜索关键词
            category_name: 课程分类（可选）

        Returns:
            list: 匹配的课程列表
        """
        from page.category import click_course_category

        courses = []
        max_clicks = 10  # 最多点击"查看更多"的次数

        try:
            # 如果指定了课程分类，先点击分类
            if category_name:
                if not click_course_category(driver, category_name):
                    return courses

            # 智能等待：等待课程列表出现
            print("  [搜索] 等待课程列表加载...")
            wait_for_elements(
                driver,
                By.XPATH,
                "//*[contains(., '学分') and contains(., '状态')]",
                timeout=10,
                min_count=1
            )

            # 循环查找课程，点击"查看更多"直到找到或全部展开
            click_count = 0
            found_target = False

            while click_count < max_clicks:
                # 查找当前页面的所有课程
                all_courses = get_all_courses_on_page(driver)

                # 根据关键词筛选
                matched_courses = []
                for course in all_courses:
                    if self._match_course(course, keyword):
                        matched_courses.append(course)

                print(f"  [搜索] 当前显示 {len(all_courses)} 个课程，匹配到 {len(matched_courses)} 个")

                # 如果找到匹配的课程，添加到结果列表
                if matched_courses:
                    found_target = True
                    courses.extend(matched_courses)
                    # 只添加新的课程（去重）
                    courses = list({c.name: c for c in courses}.values())

                    # 检查是否已经找到足够的课程
                    if len(matched_courses) >= 1:
                        break

                # 检查是否有"查看更多"按钮
                more_button = find_more_button(driver)

                if more_button:
                    print(f"  [搜索] 找到'查看更多'按钮，点击 ({click_count + 1}/{max_clicks})")
                    click_more_button(driver, more_button, lambda: wait_for_elements(
                        driver,
                        By.XPATH,
                        "//*[contains(., '学分') and contains(., '状态')]",
                        timeout=5,
                        min_count=1
                    ))
                    click_count += 1
                else:
                    print("  [搜索] 未找到'查看更多'按钮，已显示所有课程")
                    break

            print(f"  [搜索] 总共找到 {len(courses)} 个匹配的课程")
            return courses

        except Exception as e:
            print(f"  [搜索] 搜索课程失败: {e}")
            return courses

    def _match_course(self, course, keyword):
        """判断课程是否匹配关键词"""
        if not keyword:
            return True

        keyword_clean = keyword.replace(" ", "").lower()
        text = f"{course.code}{course.name}".replace(" ", "").lower()

        print(f"    [搜索] 关键词: '{keyword_clean}'")
        print(f"    [搜索] 课程代码: '{course.code}'")
        print(f"    [搜索] 课程名称: '{course.name}'")
        print(f"    [搜索] 匹配文本: '{text}'")
        print(f"    [搜索] 匹配结果: {keyword_clean in text}")

        return keyword_clean in text

    def start_selection_loop(self, driver):
        """
        开始选课循环

        Args:
            driver: WebDriver实例

        Returns:
            tuple: (success, message)
        """
        if not self.confirmed_course:
            return False, "未确认课程"

        self.running = True
        attempt_count = 0

        while self.running:
            attempt_count += 1
            print(f"  [选课] 尝试 #{attempt_count}...")

            # 查找选课按钮
            buttons = find_select_buttons(driver, self.confirmed_course)

            if not buttons:
                print("  [选课] 未找到选课按钮，重新定位课程...")
                time.sleep(0.3)  # 缩短等待时间
                continue

            # 使用确认的按钮索引
            if self.confirmed_button_index < len(buttons):
                button = buttons[self.confirmed_button_index]
            else:
                button = buttons[0]

            # 点击选课
            if not click_select_button(driver, button):
                print("  [选课] 点击选课按钮失败，重试...")
                time.sleep(0.2)  # 缩短等待时间
                continue

            # 处理弹窗
            status, message = handle_popup(driver)

            if status == "success":
                self.running = False
                return True, "选课成功！"

            elif status == "conflict":
                self.running = False
                return False, message

            elif status == "error":
                time.sleep(0.5)  # 缩短等待时间
                continue

            # 继续重试
            print(f"  [选课] {message}")
            time.sleep(0.1)  # 大幅缩短等待时间

        return False, "已停止"

    def stop(self):
        """停止选课"""
        self.running = False
