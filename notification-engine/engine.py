import yaml
from models import NotificationEvent, NotificationDecision, DecisionType
from utils import fingerprint
import storage

with open("rules.yaml") as f:
    RULES = yaml.safe_load(f)

class NotificationEngine:
    def evaluate(self, event: NotificationEvent) -> NotificationDecision:
        if event.expires_at and event.expires_at < storage.now():
            return self._decide(event, DecisionType.NEVER, "Notification expired")

        fp = event.dedupe_key or fingerprint(
            event.user_id, event.event_type, event.message
        )

        if storage.is_duplicate(fp, RULES["dedupe_ttl_seconds"]):
            return self._decide(event, DecisionType.NEVER, "Duplicate detected")

        stats = storage.get_user_stats(event.user_id)

        if event.event_type not in RULES["urgent_event_types"]:
            if stats["count"] >= RULES["max_notifications_per_hour"]:
                return self._decide(event, DecisionType.LATER, "Hourly limit exceeded")

            if storage.now() - stats["last_sent"] < RULES["cooldown_seconds"]:
                return self._decide(event, DecisionType.LATER, "Cooldown active")

        if event.event_type in RULES["low_priority_event_types"]:
            return self._decide(event, DecisionType.LATER, "Low priority event")

        storage.record_dedupe(fp)
        storage.update_user_stats(event.user_id)
        return self._decide(event, DecisionType.NOW, "Eligible for immediate delivery")

    def _decide(self, event, decision, reason):
        record = NotificationDecision(
            event_id=event.event_id,
            decision=decision,
            reason=reason
        )
        storage.audit(record.__dict__)
        return record