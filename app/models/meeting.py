import uuid
from datetime import datetime
from app.models.enums.base import MeetingType
from sqlalchemy import (
    DateTime,
    String,
    ForeignKey,
    Enum,
    UUID,
    func,
)
from sqlalchemy.orm import Mapped, mapped_column
from app.models.base import Base

class Meeting(Base):
    __tablename__ = "meetings"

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

    project_lead_id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True),
        ForeignKey("project_leads.id"),
        index=True,
    )

    meeting_time: Mapped[datetime] = mapped_column(
        DateTime(timezone=True)
    )

    meeting_type: Mapped[MeetingType] = mapped_column(
        Enum(MeetingType)
    )

    meeting_location: Mapped[str] = mapped_column(
        String(255)
    )

    google_event_id: Mapped[str] = mapped_column(
        String(255),
        nullable=True
    )

    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now()
    )

    updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        onupdate=func.now()
    )
