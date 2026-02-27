import hashlib

def fingerprint(user_id, event_type, message):
    raw = f"{user_id}|{event_type}|{message}".lower()
    return hashlib.sha256(raw.encode()).hexdigest()