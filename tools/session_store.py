class SessionStore:
    def __init__(self):
        self._store = {}

    def append_message(self, session_id, message):
        self._store.setdefault(session_id, []).append(message)

    def get_session(self, session_id):
        return self._store.get(session_id, [])
