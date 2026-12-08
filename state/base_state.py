import attrs, typing


from state.command import Command


class State:
    """
    To create default command list use:
        self_default_instructions = X
    To create command list use:
        self.create_commands(X)
    Where X: list<list>:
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
            # ["`", "Menu", self.__open_menu],
        ]
        self.commands = []
        # TODO: Make alias for print. So when you want to change display method, do it through this alias.
        # self.blit = print

    @staticmethod
    def create_empty_command(key):
        return Command(key=key)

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

    def handle_dialogue(self, *args, **kwargs):
        pass

    def display_commands(self, *args, **kwargs):
        pass

    def display(self, *args, **kwargs):
        pass

    def perform(self, *args, **kwargs):
        pass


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
