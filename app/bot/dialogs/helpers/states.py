from aiogram.fsm.context import FSMContext
from aiogram.fsm.state import State
from aiogram_dialog import DialogManager


def get_fsm(manager: DialogManager) -> FSMContext:
    return manager.middleware_data["state"]


async def set_state(fsm: FSMContext, state: State) -> None:
    await fsm.set_state(state)


async def clear_state(fsm: FSMContext) -> None:
    await fsm.clear()
