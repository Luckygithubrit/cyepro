from engine import NotificationEngine
from models import NotificationEvent
import time

engine = NotificationEngine()

event = NotificationEvent(
    event_id="evt_001",
    user_id="user_42",
    event_type="PROMOTION",
    message="Big Sale Today!",
    channel="push",
    timestamp=int(time.time())
)

decision = engine.evaluate(event)
print(decision)