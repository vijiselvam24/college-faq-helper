import time
from collections import deque


class Limiter:
    """Allow at most `limit` calls in any period of `seconds`."""

    def __init__(self, limit=10, seconds=60):
        self.limit = limit
        self.seconds = seconds
        self.calls = deque()

    def allow(self):
        now = time.monotonic()
        while self.calls and now - self.calls[0] >= self.seconds:
            self.calls.popleft()
        if len(self.calls) >= self.limit:
            return False
        self.calls.append(now)
        return True
