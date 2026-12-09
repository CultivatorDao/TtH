import typing

from state.base_state import Push, Pop, Reset, StateResult
from state.adventure_state import AdventureState
from state.menu_state import MenuState



class StateManager:

    def __init__(self, engine):
        self.engine = engine
        self.states_stack = []
        self.__set_initial_state("Adventure")

    @property
    def current_state(self):
        return self.states_stack[-1]

    def __set_initial_state(self, state_name: typing.Literal["Adventure", "Battle", "Menu", "Main Menu"]):
        self.change_state(state_name)

    def change_state(self, state_name: typing.Literal["Adventure", "Battle", "Menu", "Main Menu"]):
        """Only for main states such as:
                Adventure, Battle, Menu, Main Menu
        """
        match state_name:
            case "Adventure":
                self.apply_state(Push(AdventureState(engine=self.engine)))
            case "Battle":
                pass
            case "Menu":
                self.apply_state(Push(MenuState(engine=self.engine)))
            case "Main Menu":
                pass

    def display_state(self, console):
        self.current_state.display(console)

    def handle_event(self, event):
        state_result = self.current_state.perform(event)
        self.apply_state(state_result)

    def apply_state(self, result: StateResult):
        match result:
            case Pop():
                self.states_stack.pop()
            case Push(state=state):
                self.states_stack.append(state)
            case Reset(state=state):
                self.states_stack.clear()
                self.states_stack.append(state)
            case None:
                pass
            case _:
                raise TypeError(result)

