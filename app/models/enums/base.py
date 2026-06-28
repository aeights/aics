from enum import Enum as PyEnum

class ChatRole(PyEnum):
    user = "user"
    assistant = "assistant"
    system = "system"


class ProjectLeadStatus(PyEnum):
    new = "new"
    contacted = "contacted"
    converted = "converted"
    rejected = "rejected"


class ProjectStatus(PyEnum):
    active = "active"
    pending = "pending"
    completed = "completed"
    cancelled = "cancelled"


class MeetingType(PyEnum):
    online = "online"
    offline = "offline"


class TicketCategory(PyEnum):
    bug = "bug"
    feature = "feature"
    support = "support"


class TicketPriority(PyEnum):
    low = "low"
    medium = "medium"
    high = "high"


class TicketStatus(PyEnum):
    open = "open"
    progress = "progress"
    closed = "closed"