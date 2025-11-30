from project.core.a2a_protocol import receive_message, send_message, make_message
from project.core.observability import log_event
from project.memory.session_memory import SessionMemory

class Evaluator:
    def __init__(self, session_store: SessionMemory):
        self.session_store = session_store

    def listen_and_evaluate_once(self):
        msg = receive_message("evaluator_queue")
        if not msg:
            return None

        payload = msg["payload"]
        out = payload.get("outputs", {})

        report = {"task_id": payload["task_id"], "pass": True, "scores": {}, "comments": []}

        if "rewrites" in out:
            report["scores"]["rewrites_score"] = 1.0

        self.session_store.append_audit(report)

        res = make_message("evaluator", "planner", self.session_store.session_id, "review_result", report)
        send_message("planner_queue", res)

        log_event("evaluator.evaluated", report)
        return report
