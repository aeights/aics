import uuid
from datetime import datetime
from app.models.enums.base import ProjectLeadStatus
from sqlalchemy import (
    DateTime,
    String,
    ForeignKey,
    Integer,
    Text,
    Enum,
    UUID,
    func,
)
from sqlalchemy.orm import Mapped, mapped_column
from app.models.base import Base

class ProjectLead(Base):
    __tablename__ = "project_leads"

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

    project_type: Mapped[str] = mapped_column(String(100))

    platform: Mapped[str] = mapped_column(String(100))

    requirements: Mapped[str] = mapped_column(Text)

    budget: Mapped[int] = mapped_column(Integer)

    status: Mapped[ProjectLeadStatus] = mapped_column(
        Enum(ProjectLeadStatus)
    )

    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now()
    )
