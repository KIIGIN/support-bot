from aiogram.fsm.state import State, StatesGroup


class MainMenuSG(StatesGroup):
    CHOOSING_ACTION = State()


class CreatingTicketSG(StatesGroup):
    WRITING_QUESTION = State()
    WAITING_RESPONSE = State()
