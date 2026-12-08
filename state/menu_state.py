from .base_state import State, Pop


class MenuState(State):

    def __init__(self, engine):
        super().__init__(engine)
        self.set_default([], blank=True)
        self.previous = None
        self.create_commands(
            [
                ["1", "Save", self.engine.save],
                ["2", "Load", self.engine.load],
                ["e", "Close", self.close_menu],
                ["q", "Exit", self.engine.exit]
            ]
        )

    @staticmethod
    def close_menu():
        return Pop()

    def display_commands(self, *args, **kwargs):
        print(*self.commands)

    def display(self, *args, **kwargs):
        # self.display_commands()
        pass

    def perform(self, action):
        return action.execute()

