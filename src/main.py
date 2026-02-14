from pywintypes import error as WinException

from autoclicker import Autoclicker
from exceptions import HwndException
from logger import Logger
from mouse_actions import MouseAction, MouseClick, MouseMove
from strings import TITLE_STR, CMD_TITLE_STR, PAUSE_CMD_STR, QUIT_CMD_STR, EXIT_STR


def register_actions(ac: Autoclicker):
    # 
    # Register your mouse clicking/moving logic here
    #

    # Example actions
    click_action = MouseClick(200, 200)  # (x, y) position to click with the mouse
    move_action = MouseMove(100, 100)  # (x, y) position to move the mouse

    # method 1: register actions individually
    ac.register_action(click_action)
    ac.register_action(move_action)

    # method 2: register a list of actions
    actions: list[MouseAction] = []
    actions.append(click_action)
    actions.append(move_action)
    ac.register_actions(actions)

def main() -> None:    
    print(TITLE_STR, CMD_TITLE_STR, PAUSE_CMD_STR, QUIT_CMD_STR, sep="\n")
    try:
        autoclicker = Autoclicker('window name')
        autoclicker.hwnd_timeout = 15  # timeout to wait for window handle - default: 15 s
        autoclicker.target_FPS = 120  # target FPS for clicks/moves - default: 120 FPS
        register_actions(autoclicker)
        autoclicker.run()
    except HwndException:
        Logger.error("Target window not found.")
    except WinException:
        Logger.error("Handle to window is lost.")
    finally:
        print(EXIT_STR)


if __name__ == '__main__':
      main()