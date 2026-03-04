#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Chrome驱动管理
"""

import socket
import time
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager

from config import CHROME_DEBUG_PORT, CHROME_PATH
from .wait import wait_for_element, By


class ChromeDriver:
    """Chrome驱动管理类"""

    def __init__(self):
        self.driver = None
        self.is_connected = False

    def check_port_available(self, port):
        """检查端口是否可用"""
        try:
            sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            sock.settimeout(1)
            result = sock.connect_ex(('127.0.0.1', port))
            sock.close()
            return result == 0
        except:
            return False

    def connect_to_existing(self):
        """
        连接到已打开的Chrome浏览器

        Returns:
            bool: 是否连接成功
        """
        try:
            if not self.check_port_available(CHROME_DEBUG_PORT):
                print(f"[驱动] 端口 {CHROME_DEBUG_PORT} 不可用")
                raise Exception(
                    f"无法连接到Chrome调试端口 {CHROME_DEBUG_PORT}\n\n"
                    f"请确保Chrome使用以下命令启动:\n"
                    f'"{CHROME_PATH}" --remote-debugging-port={CHROME_DEBUG_PORT}'
                )

            chrome_options = webdriver.ChromeOptions()
            chrome_options.add_experimental_option("debuggerAddress", f"127.0.0.1:{CHROME_DEBUG_PORT}")
            chrome_options.add_argument("--disable-blink-features=AutomationControlled")
            chrome_options.add_experimental_option("excludeSwitches", ["enable-automation"])
            chrome_options.add_experimental_option('useAutomationExtension', False)

            self.driver = webdriver.Chrome(options=chrome_options)
            self.is_connected = True
            print("[驱动] 成功连接到已打开的Chrome浏览器")
            return True
        except Exception as e:
            print(f"[驱动] 连接Chrome失败: {e}")
            raise

    def launch_new(self):
        """
        启动新的Chrome浏览器

        Returns:
            bool: 是否启动成功
        """
        try:
            chrome_options = webdriver.ChromeOptions()
            chrome_options.add_argument("--disable-blink-features=AutomationControlled")
            chrome_options.add_experimental_option("excludeSwitches", ["enable-automation"])
            chrome_options.add_experimental_option('useAutomationExtension', False)

            try:
                service = Service(ChromeDriverManager().install())
                self.driver = webdriver.Chrome(service=service, options=chrome_options)
            except Exception as e:
                print(f"[驱动] ChromeDriver安装失败: {e}")
                # 尝试使用系统Chrome
                try:
                    service = Service(executable_path=CHROME_PATH)
                    self.driver = webdriver.Chrome(service=service, options=chrome_options)
                except:
                    raise e

            self.is_connected = True
            print("[驱动] 已启动新的Chrome浏览器")
            return True
        except Exception as e:
            print(f"[驱动] 启动浏览器失败: {e}")
            raise

    def navigate(self, url, wait_time=3):
        """
        导航到指定URL

        Args:
            url: 目标URL
            wait_time: 等待时间（秒）
        """
        if not self.driver:
            raise Exception("浏览器未连接")

        print(f"[驱动] 导航到: {url}")
        self.driver.get(url)
        time.sleep(wait_time)

    def close(self):
        """关闭浏览器连接（不关闭已打开的窗口）"""
        if self.driver:
            self.driver = None
            self.is_connected = False
            print("[驱动] 已断开浏览器连接")

    @property
    def ready(self):
        """检查浏览器是否准备就绪"""
        return self.is_connected and self.driver is not None
