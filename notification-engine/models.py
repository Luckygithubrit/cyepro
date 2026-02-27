from dataclasses import dataclass
from enum import Enum
from typing import Optional, Dict
import time

class DecisionType(Enum):
    NOW = "NOW"
    LATER = "LATER"
    NEVER = "NEVER"

@dataclass
class NotificationEvent:
    event_id: str
    user_id: str
    event_type: str
    message: str
    channel: str
    timestamp: int = int(time.time())
    source: Optional[str] = None
    priority_hint: Optional[str] = None
    dedupe_key: Optional[str] = None
    expires_at: Optional[int] = None
    metadata: Optional[Dict] = None

@dataclass
class NotificationDecision:
    event_id: str
    decision: DecisionType
    reason: str
    timestamp: int = int(time.time())