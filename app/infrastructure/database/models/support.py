from sqlalchemy import BigInteger
from sqlalchemy.orm import Mapped, mapped_column

from app.infrastructure.database.models.base import Base


class Support(Base):
    __tablename__ = "supports"

    tg_id: Mapped[int] = mapped_column(BigInteger, unique=True)
    name: Mapped[str]
    status: Mapped[str]
