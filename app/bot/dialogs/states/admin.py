from aiogram.fsm.state import State, StatesGroup


class AdminMenuSG(StatesGroup):
    CHOOSING_ACTION = State()


class AdminOperatorsSG(StatesGroup):
    VIEWING_LIST = State()
    VIEWING_INFO = State()


class AdminAddOperatorSG(StatesGroup):
    CHOOSING_FIELD = State()
    ENTERING_VALUE = State()


class AdminEditSupportSG(StatesGroup):
    CHOOSING_FIELD = State()
    ENTERING_VALUE = State()
