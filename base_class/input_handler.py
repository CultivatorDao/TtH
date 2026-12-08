import tcod.event

from state.command import Command


class InputHandler:

    def __init__(self, engine):
        self.engine = engine
        self.commands = []

    def get_command(self, context):

        self.commands = self.engine.state_manager.current_state.commands

        for event in tcod.event.wait():
            context.convert_event(event)  # Sets tile coordinates for mouse events.

            if isinstance(event, tcod.event.Quit):
                raise SystemExit()
            elif isinstance(event, tcod.event.WindowResized) and event.type == "WindowSizeChanged":
                pass  # The next call to context.new_console may return a different size.
            elif isinstance(event, tcod.event.KeyDown):
                sym = chr(event.sym.value)
                for action in self.commands:
                    if action.key == sym.upper():
                        return action
                return Command(key=sym.lower())

        return Command(key='')
