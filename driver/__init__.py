#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""浏览器驱动模块"""

from .chrome import ChromeDriver
from .wait import (
    wait_for_element,
    wait_for_elements,
    wait_for_visible
)

__all__ = [
    'ChromeDriver',
    'wait_for_element',
    'wait_for_elements',
    'wait_for_visible'
]
