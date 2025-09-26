from app.domain.dtos.ticket import (
    TicketReadDTO, TicketCreateDTO, TicketUpdateDTO, TicketWithMessagesDTO,
)
from app.domain.enums.statuses import TicketStatus
from app.infrastructure.database.models import Ticket
from app.infrastructure.database.repositories import TicketRepository


class TicketService:
    def __init__(self, ticket_repo: TicketRepository):
        self._ticket_repo = ticket_repo

    async def add(self, user_id: int) -> TicketReadDTO:
        dto = TicketCreateDTO(
            user_id=user_id,
            operator_tg_id=None,
            status=TicketStatus.WAITING,
        )
        model = await self._ticket_repo.add(Ticket(**dto.model_dump()))
        return TicketReadDTO.model_validate(model)

    async def get_by_id(self, ticket_id: int) -> TicketReadDTO | None:
        model = await self._ticket_repo.get_by_id(ticket_id)
        return TicketReadDTO.model_validate(model) if model else None

    async def get_open_ticket_for_user(self, user_id: int) -> TicketReadDTO | None:
        model = await self._ticket_repo.get_by_filters(
            Ticket.user_id == user_id,
            Ticket.status == TicketStatus.WAITING,
            Ticket.operator_tg_id == None,
        )
        return TicketReadDTO.model_validate(model) if model else None

    async def get_with_messages(self, ticket_id: int) -> TicketWithMessagesDTO | None:
        model = await self._ticket_repo.get_with_messages(ticket_id)
        return TicketWithMessagesDTO.model_validate(model) if model else None

    async def list_open_with_messages(self) -> list[TicketWithMessagesDTO]:
        models = await self._ticket_repo.list_open_with_messages()
        return [TicketWithMessagesDTO.model_validate(mdl) for mdl in models]

    async def update_by_id(
        self, ticket_id: int, upd_dto: TicketUpdateDTO,
    ):
        upd_model = await self._ticket_repo.update_by_id(
            ticket_id,
            **upd_dto.model_dump(exclude_unset=True),
        )
        return TicketReadDTO.model_validate(upd_model) if upd_model else None

    async def update_open_by_id(
        self, ticket_id: int, upd_dto: TicketUpdateDTO,
    ) -> TicketReadDTO | None:
        upd_model = await self._ticket_repo.update_one(
            Ticket.id == ticket_id,
            Ticket.status == TicketStatus.WAITING,
            Ticket.operator_tg_id == None,
            **upd_dto.model_dump(exclude_unset=True),
        )
        return TicketReadDTO.model_validate(upd_model) if upd_model else None

    async def delete_by_id(self, ticket_id: int) -> bool:
        is_deleted = await self._ticket_repo.delete_by_id(ticket_id)
        return is_deleted
