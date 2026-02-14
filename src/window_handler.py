from win32.lib import win32con
from win32 import win32gui
from win32 import win32api

from mouse_actions import MouseAction, MouseClick, MouseMove


class WindowHandler:
    def __init__(self, window_title: str) -> None:
        self.hwnd: int = 0
        self.find_hwnd(window_title)

    def find_hwnd(self, window_title: str) -> None:
        target_hwnd: int = 0

        def enum_handler(hwnd, _):
            nonlocal target_hwnd
            if win32gui.IsWindowVisible(hwnd):
                current_hwnd_title = win32gui.GetWindowText(hwnd)
                if window_title in current_hwnd_title.lower():
                    target_hwnd = hwnd

        win32gui.EnumWindows(enum_handler, None)
        self.hwnd = target_hwnd

    def mouse_move(self, move_position: MouseAction) -> None:
        win32api.PostMessage(self.hwnd, win32con.WM_MOUSEMOVE, 0, move_position.as_long())

    def mouse_click(self, click_position: MouseAction) -> None:
        win32api.PostMessage(self.hwnd, win32con.WM_LBUTTONDOWN, win32con.MK_LBUTTON, click_position.as_long())
        win32api.PostMessage(self.hwnd, win32con.WM_LBUTTONUP, 0, click_position.as_long())
    
    def mouse_action(self, position: MouseAction):
        if isinstance(position, MouseClick):
            return self.mouse_click(position)
        if isinstance(position, MouseMove):
            return self.mouse_move(position)