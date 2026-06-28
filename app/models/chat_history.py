import uuid
from datetime import datetime
from app.models.enums.base import ChatRole
from sqlalchemy import (
    ForeignKey,
    DateTime,
    Text,
    JSON,
    Enum,
    Numeric,
    UUID,
    func,
)
from sqlalchemy.orm import Mapped, mapped_column
from app.models.base import Base

class ChatHistory(Base):
    __tablename__ = "chat_histories"

    id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True),
        primary_key=True,
        default=uuid.uuid4,
    )

    conversation_id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True),
        ForeignKey("conversations.id"),
        index=True,
    )

    role: Mapped[ChatRole] = mapped_column(
        Enum(ChatRole)
    )

    content: Mapped[str] = mapped_column(Text)

    token: Mapped[float] = mapped_column(
        Numeric
    )

    history_metadata: Mapped[dict] = mapped_column(
        JSON,
        nullable=True
    )

    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now()
    )