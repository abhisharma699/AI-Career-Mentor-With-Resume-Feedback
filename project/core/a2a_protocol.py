import uuid, time
from typing import Dict, Any, Optional

QUEUES = {
    "worker_queue": [],
    "evaluator_queue": [],
    "planner_queue": []
}

def make_message(from_agent: str, to_agent: str, session_id: str, type: str, payload: Dict[str, Any], correlation_id: Optional[str]=None, priority: str="normal") -> Dict[str, Any]:
    return {
        "message_id": str(uuid.uuid4()),
        "from": from_agent,
        "to": to_agent,
        "session_id": session_id,
        "timestamp": time.time(),
        "type": type,
        "correlation_id": correlation_id,
        "payload": payload,
        "priority": priority
    }

def send_message(queue_name: str, message: Dict[str, Any]):
    if queue_name not in QUEUES:
        QUEUES[queue_name] = []
    QUEUES[queue_name].append(message)

def receive_message(queue_name: str):
    q = QUEUES.get(queue_name, [])
    if not q:
        return None
    return q.pop(0)

def peek_queue(queue_name: str):
    return list(QUEUES.get(queue_name, []))
