from enum import Enum

import text_style


class LogLevel(Enum):
    INFO = 0
    WARNING = 1
    ERROR = 2


class Logger:
    @staticmethod
    def log(level: LogLevel, message: str) -> None:
        log_str = ""
        match level:
            case LogLevel.INFO:
                log_str += f"{text_style.BOLD}[ INFO ]"
            case LogLevel.WARNING:
                log_str += f"{text_style.BOLD}{text_style.YELLOW}[ WARNING ]"
            case LogLevel.ERROR:
                log_str += f"{text_style.BOLD}{text_style.RED}[ ERROR ]"
        log_str += f"{text_style.NONE} {message}"
        print(log_str)
    
    @staticmethod
    def info(message: str) -> None:
        return Logger.log(LogLevel.INFO, message)
    
    @staticmethod
    def warning(message: str) -> None:
        return Logger.log(LogLevel.WARNING, message)
    
    @staticmethod
    def error(message: str) -> None:
        return Logger.log(LogLevel.ERROR, message)