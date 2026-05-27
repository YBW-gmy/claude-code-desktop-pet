import queue
import threading
import uuid
import time
from dataclasses import dataclass, field
from typing import Optional


@dataclass
class PendingRequest:
    request_id: str
    hook_event_name: str
    tool_name: str
    tool_input: dict
    is_notification: bool = False
    decision: Optional[str] = None
    event: threading.Event = field(default_factory=threading.Event)
    created_at: float = field(default_factory=time.time)


class StateManager:
    def __init__(self):
        self._queue: queue.Queue[PendingRequest] = queue.Queue()
        self._current: Optional[PendingRequest] = None
        self._requests_by_id: dict[str, PendingRequest] = {}
        self._lock = threading.Lock()

    def submit(self, payload: dict) -> PendingRequest:
        req = PendingRequest(
            request_id=str(uuid.uuid4())[:8],
            hook_event_name=payload.get("hook_event_name", ""),
            tool_name=payload.get("tool_name", "unknown"),
            tool_input=payload.get("tool_input", {}),
            is_notification=payload.get("is_notification", False),
        )
        with self._lock:
            self._requests_by_id[req.request_id] = req
        self._queue.put(req)
        return req

    def submit_notification(self, payload: dict) -> PendingRequest:
        payload["is_notification"] = True
        return self.submit(payload)

    def get_next(self) -> Optional[PendingRequest]:
        try:
            self._current = self._queue.get_nowait()
            return self._current
        except queue.Empty:
            return None

    def resolve(self, request_id: str, decision: str):
        with self._lock:
            req = self._requests_by_id.get(request_id)
        if req:
            req.decision = decision
            req.event.set()

    def wait_for_decision(self, request_id: str, timeout: float) -> Optional[str]:
        with self._lock:
            req = self._requests_by_id.get(request_id)
        if not req:
            return None
        if req.event.wait(timeout):
            return req.decision
        return None

    def cleanup(self, request_id: str):
        with self._lock:
            self._requests_by_id.pop(request_id, None)
        if self._current and self._current.request_id == request_id:
            self._current = None

    @property
    def pending_count(self) -> int:
        return self._queue.qsize()


state = StateManager()
