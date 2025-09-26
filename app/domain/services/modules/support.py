from app.domain.dtos.support import (
    SupportCreateDTO, SupportReadDTO, SupportUpdateDTO,
)
from app.domain.enums.statuses import SupportStatus
from app.infrastructure.database.models import Support
from app.infrastructure.database.repositories import SupportRepository


class SupportService:
    def __init__(self, support_repository: SupportRepository):
        self._support_repo = support_repository

    async def add(self, telegram_id: int, name: str) -> SupportReadDTO:
        dto = SupportCreateDTO(tg_id=telegram_id, name=name)
        model = await self._support_repo.add(Support(**dto.model_dump()))
        return SupportReadDTO.model_validate(model)

    async def get_by_id(self, operator_id: int) -> SupportReadDTO | None:
        model = await self._support_repo.get_by_id(operator_id)
        return SupportReadDTO.model_validate(model) if model else None

    async def get_by_tg_id(self, telegram_id: int) -> SupportReadDTO | None:
        model = await self._support_repo.get_by_filters(Support.tg_id == telegram_id)
        return SupportReadDTO.model_validate(model) if model else None

    async def get_all(self):
        models = await self._support_repo.get_all()
        return [SupportReadDTO.model_validate(mdl) for mdl in models]

    async def update_by_tg_id(
        self, telegram_id: int, upd_dto: SupportUpdateDTO,
    ) -> SupportReadDTO | None:
        upd_model = await self._support_repo.update_by_filters(
            Support.tg_id == telegram_id,
            **upd_dto.model_dump(exclude_unset=True)
        )
        return SupportReadDTO.model_validate(upd_model) if upd_model else None

    async def update_by_id(
        self, support_id: int, upd_dto: SupportUpdateDTO,
    ) -> SupportReadDTO | None:
        upd_model = await self._support_repo.update_by_id(
            support_id,
            **upd_dto.model_dump(exclude_unset=True)
        )
        return SupportReadDTO.model_validate(upd_model) if upd_model else None

    async def exist_by_tg_id(self, telegram_id: int) -> bool:
        return await self._support_repo.exists(
            Support.tg_id == telegram_id,
        )

    async def delete_by_id(self, support_id: int) -> bool:
        is_deleted = await self._support_repo.delete_by_id(support_id)
        return is_deleted
