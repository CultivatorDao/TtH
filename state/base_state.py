import attrs, typing

from state.command import Command


class State:
    """
    To create default command list use:

    .. code-block:: python

        self_default_instructions = X

    To create command list use:

    .. code-block:: python

        self.create_commands(X)

    Where X: list<list>:

    .. code-block:: python

        [
            [
                key: string,
                name: string,
                command: function,
                hide_button: bool
            ],
            ...
        ]
    """

    def __init__(self, engine):
        self.engine = engine
        self.name = ""
        self._default_instructions = [
            ["ESCAPE", "Menu", self.__open_menu],
        ]
        self.commands = []

    def __open_menu(self):
        return self.engine.state_manager.change_state("Menu")

    def set_default(self, instructions: list, blank=False):
        """
        Set default commands. If blank set True other default commands will be deleted.
        :param instructions: list<list>
        :param blank: bool
        :return: None
        """
        if blank:
            self._default_instructions = instructions
        else:
            self._default_instructions.extend(instructions)

    def create_commands(self, instructions: list):
        for instruction in instructions + self._default_instructions:
            self.commands.append(Command.from_array(instruction))

    def display_commands(self, x, y, text_color, alignment, console):
        x_offset = 0
        y_offset = 0
        for command in self.commands:
            console.print(x=x+x_offset, y=y+y_offset, string=command.string, fg=text_color)
            x_offset += command.length

    def display(self, *args, **kwargs):
        pass

    def perform(self, action, *args, **kwargs):
        return action.execute()


@attrs.define()
class Push:

    state: State


@attrs.define()
class Pop:
    """"""


@attrs.define()
class Reset:

    state: State


StateResult: typing.TypeAlias = "Pop | Push | Reset | None"
