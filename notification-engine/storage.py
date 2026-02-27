import time

DEDUP_CACHE = {}
USER_STATS = {}
AUDIT_LOG = []

def now():
    return int(time.time())

def record_dedupe(fp):
    DEDUP_CACHE[fp] = now()

def is_duplicate(fp, ttl):
    return fp in DEDUP_CACHE and now() - DEDUP_CACHE[fp] < ttl

def get_user_stats(user_id):
    return USER_STATS.get(user_id, {"count": 0, "last_sent": 0})

def update_user_stats(user_id):
    stats = USER_STATS.get(user_id, {"count": 0, "last_sent": 0})
    stats["count"] += 1
    stats["last_sent"] = now()
    USER_STATS[user_id] = stats

def audit(entry):
    AUDIT_LOG.append(entry)