import text_style
from settings import PAUSE_KEY, QUIT_KEY

TITLE_STR = f"{text_style.BOLD}{text_style.CYAN}[ AUTOCLICKER ]{text_style.NONE}"
CMD_TITLE_STR = f"\t{text_style.BOLD}Keyboard commands:{text_style.NONE}"
PAUSE_CMD_STR = f"\t[ {text_style.BOLD}{text_style.PURPLE}{PAUSE_KEY}{text_style.NONE} ] Pause"
QUIT_CMD_STR = f"\t[ {text_style.BOLD}{text_style.PURPLE}{QUIT_KEY}{text_style.NONE} ] Quit"
EXIT_STR = f"{text_style.BOLD}{text_style.CYAN}[ FINISHED ]{text_style.NONE}"