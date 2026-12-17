import abc

from gui.general.gui_object import GuiObject


class Group(abc.ABC):

    def __init__(self, children: list[GuiObject]):
        self.children = children


    @abc.abstractmethod
    def align_content(self) -> None:
        ...
