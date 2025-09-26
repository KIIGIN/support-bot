from sqlalchemy import BigInteger, ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.infrastructure.database.models.base import Base


class Ticket(Base):
    __tablename__ = "tickets"

    user_id: Mapped[int] = mapped_column(BigInteger)
    operator_tg_id: Mapped[int | None] = mapped_column(
        BigInteger,
        ForeignKey(
            "supports.tg_id",
            ondelete="SET NULL",
            name="fk_tickets_support_tg_id",
        ),
    )
    status: Mapped[str]

    messages: Mapped[list["Message"]] = relationship(
        "Message",
        back_populates="ticket",
        lazy="selectin",
        order_by="Message.created_at",
        cascade="all, delete-orphan",
        passive_deletes=True,
    )
