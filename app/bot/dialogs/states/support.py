from aiogram.fsm.state import State, StatesGroup


class ModerateSG(StatesGroup):
    VIEWING_TICKETS = State()
    VIEWING_TICKET = State()
    HANDLING_TICKET = State()
