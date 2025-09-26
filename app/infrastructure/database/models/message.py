from sqlalchemy import BigInteger, ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.infrastructure.database.models.base import Base


class Message(Base):
    __tablename__ = "messages"

    ticket_id: Mapped[int] = mapped_column(
        ForeignKey(
            "tickets.id",
            ondelete="CASCADE",
            name="fk_messages_ticket_id",
        ),
    )
    sender_id: Mapped[int] = mapped_column(BigInteger)
    sender_role: Mapped[str]
    text: Mapped[str]

    ticket: Mapped["Ticket"] = relationship(
        "Ticket", back_populates="messages",
    )
