import uuid
from datetime import datetime
from app.models.enums.base import TicketCategory, TicketPriority, TicketStatus
from sqlalchemy import (
    DateTime,
    ForeignKey,
    Text,
    Enum,
    UUID,
    func,
)
from sqlalchemy.orm import Mapped, mapped_column
from app.models.base import Base

class SupportTicket(Base):
    __tablename__ = "support_tickets"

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

    project_id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True),
        ForeignKey("projects.id"),
        index=True,
    )

    category: Mapped[TicketCategory] = mapped_column(
        Enum(TicketCategory)
    )

    priority: Mapped[TicketPriority] = mapped_column(
        Enum(TicketPriority)
    )

    status: Mapped[TicketStatus] = mapped_column(
        Enum(TicketStatus)
    )

    description: Mapped[str] = mapped_column(Text)

    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now()
    )

    updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        onupdate=func.now()
    )
