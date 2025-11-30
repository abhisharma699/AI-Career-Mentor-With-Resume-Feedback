from project.core.observability import log_event
import uuid

class SessionMemory:
    def __init__(self):
        self.session_id = str(uuid.uuid4())
        self.store = {}
        self.audit = []

    def create_session_if_missing(self):
        if not getattr(self, "session_id", None):
            self.session_id = str(uuid.uuid4())

    def set(self, k, v):
        self.store[k] = v
        log_event("memory.set", {"key": k})

    def get(self, k, d=None):
        return self.store.get(k, d)

    def append_audit(self, e):
        self.audit.append(e)
        log_event("memory.audit", e)
