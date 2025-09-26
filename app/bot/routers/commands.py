from aiogram import Router
from aiogram.filters import CommandStart, Command
from aiogram.fsm.context import FSMContext
from aiogram.types import Message
from aiogram_dialog import DialogManager, StartMode, ShowMode

from app.bot.dialogs.states.admin import AdminMenuSG
from app.bot.dialogs.states.support import ModerateSG
from app.bot.dialogs.states.user import MainMenuSG, CreatingTicketSG
from app.bot.filters.user import IsRole
from app.domain.enums.roles import UserRole

commands_router = Router()


@commands_router.message(CommandStart())
async def process_start_command(
    message: Message,
    dialog_manager: DialogManager,
    state: FSMContext,
) -> None:
    current_state = await state.get_state()
    if current_state in {
        CreatingTicketSG.WAITING_RESPONSE,
        ModerateSG.HANDLING_TICKET
    }:
        await message.answer("Команда недоступна во время активного диалога.")
        return
    await dialog_manager.start(
        state=MainMenuSG.CHOOSING_ACTION,
        mode=StartMode.RESET_STACK,
        show_mode=ShowMode.DELETE_AND_SEND,
    )


@commands_router.message(
    Command("moderate"),
    IsRole([UserRole.SUPPORT, UserRole.ADMIN])
)
async def process_moderate_command(
    message: Message,
    dialog_manager: DialogManager,
    state: FSMContext,
) -> None:
    current_state = await state.get_state()
    if current_state in {ModerateSG.HANDLING_TICKET}:
        await message.answer("Команда недоступна во время активного диалога.")
        return
    await dialog_manager.start(
        state=ModerateSG.VIEWING_TICKETS,
        mode=StartMode.RESET_STACK,
        show_mode=ShowMode.DELETE_AND_SEND,
    )


@commands_router.message(Command("admin"), IsRole([UserRole.ADMIN]))
async def process_admin_command(
    message: Message,
    dialog_manager: DialogManager,
) -> None:
    await dialog_manager.start(
        state=AdminMenuSG.CHOOSING_ACTION,
        mode=StartMode.RESET_STACK,
        show_mode=ShowMode.DELETE_AND_SEND,
    )
