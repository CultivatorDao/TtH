from __future__ import annotations
import abc

import tcod

class GuiObject(abc.ABC):

    def __init__(self, x: int = 0, y: int = 0):
        self.x = x
        self.y = y

    @property
    @abc.abstractmethod
    def width(self) -> int:
        ...

    @property
    @abc.abstractmethod
    def height(self) -> int:
        ...

    @abc.abstractmethod
    def draw(self, console: tcod.console.Console) -> None:
        ...

