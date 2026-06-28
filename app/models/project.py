import uuid
from datetime import datetime
from app.models.enums.base import ProjectStatus
from sqlalchemy import (
    DateTime,
    String,
    ForeignKey,
    JSON,
    Enum,
    UUID,
    func,
)
from sqlalchemy.orm import Mapped, mapped_column
from app.models.base import Base

class Project(Base):
    __tablename__ = "projects"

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

    name: Mapped[str] = mapped_column(String(150))

    type: Mapped[str] = mapped_column(String(100))

    status: Mapped[ProjectStatus] = mapped_column(
        Enum(ProjectStatus)
    )

    details: Mapped[dict] = mapped_column(
        JSON,
        nullable=True
    )

    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now()
    )
