#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""页面交互模块"""

from .category import (
    get_course_categories,
    click_course_category
)
from .more_button import (
    find_more_button,
    click_more_button
)
from .course_list import get_all_courses_on_page
from .course_expand import expand_course
from .select_button import (
    find_select_buttons,
    click_select_button
)
from .popup import handle_popup

__all__ = [
    'get_course_categories',
    'click_course_category',
    'find_more_button',
    'click_more_button',
    'get_all_courses_on_page',
    'expand_course',
    'find_select_buttons',
    'click_select_button',
    'handle_popup'
]
