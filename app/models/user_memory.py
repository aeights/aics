import uuid
from datetime import datetime
from sqlalchemy import (
    DateTime,
    String,
    ForeignKey,
    Boolean,
    Text,
    UUID,
    func,
)
from sqlalchemy.orm import Mapped, mapped_column
from app.models.base import Base

class UserMemory(Base):
    __tablename__ = "user_memories"

    id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True),
        primary_key=True,
        default=uuid.uuid4,
    )

    user_id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True),
        ForeignKey("users.id"),
        index=True,
    )

    key: Mapped[str] = mapped_column(
        String(120)
    )

    value: Mapped[str] = mapped_column(
        Text
    )

    importance: Mapped[bool] = mapped_column(
        Boolean,
        default=False,
        server_default="false"
    )

    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now()
    )
