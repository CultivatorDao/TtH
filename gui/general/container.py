import abc

from gui.general.gui_object import GuiObject


class Container(abc.ABC):

    def __init__(self, child: GuiObject):
        self.child = child