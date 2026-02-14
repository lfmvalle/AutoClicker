from window_handler import WindowHandler
import keyboard as kb
import time

from exceptions import HwndException
from logger import Logger
from mouse_actions import MouseAction, MouseClick, MouseMove
from settings import PAUSE_KEY, QUIT_KEY


class Autoclicker:
    def __init__(self, window_name: str) -> None:
        self.window_name = window_name
        self._window = WindowHandler(self.window_name)
        self.hwnd_timeout: int = 15
        self.target_FPS: int = 120

        # mouse actions to execute
        self.mouse_actions: list[MouseAction] = []

        # Autoclicker state
        self._running = False
        self._paused = False

        # register callbacks to keyboard events to pause/stop autoclicker
        kb.on_press_key(QUIT_KEY, self._toggle_running)
        kb.on_press_key(PAUSE_KEY, self._toggle_pause)
    
    def _toggle_pause(self, e: kb.KeyboardEvent):
        self._paused = not self._paused
    
    def _toggle_running(self, e: kb.KeyboardEvent):
        self._running = not self._running

    @property
    def _frame_time(self) -> float:
        return 1/self.target_FPS
    
    def _wait_for_window_handle(self) -> None:
        current_time = 0
        while not self._window.hwnd:
            Logger.warning(f"Waiting for window handle... {self.hwnd_timeout - current_time} s")
            self._window.find_hwnd(self.window_name)
            if self._window.hwnd:
                break
            if current_time >= self.hwnd_timeout:
                raise HwndException("No handle to Cookie Clicker window.")
            current_time += 1
            time.sleep(1)
        Logger.info("Window handle found!")
    
    def _autoclicker_loop(self) -> None:
        self._running = True
        while self._running:
            start_time = time.perf_counter()

            if not self._paused:
                for action in self.mouse_actions:
                    self._window.mouse_action(action)  # will raise WinException if handle is lost
            
            end_time = time.perf_counter()
            delta_time = end_time - start_time
            
            # avoid overload of system calls and risk of freezing the window by locking the FPS
            if delta_time < self._frame_time:
                time.sleep(self._frame_time - delta_time)
    
    def run(self):
        self._wait_for_window_handle() # raise HwndException if no window is found after the timeout
        return self._autoclicker_loop()
    
    def register_action(self, action: MouseAction):
        self.mouse_actions.append(action)
    
    def register_actions(self, actions: list[MouseAction]):
        self.mouse_actions += actions