from abc import ABC
from dataclasses import dataclass
from win32api import MAKELONG


@dataclass
class MouseAction(ABC):
    x: int
    y: int

    def as_long(self):
        return MAKELONG(self.x, self.y)


@dataclass
class MouseMove(MouseAction): ...


@dataclass
class MouseClick(MouseAction): ...