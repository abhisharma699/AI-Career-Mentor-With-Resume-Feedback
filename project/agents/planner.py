from typing import Dict, Any
import uuid
from project.core.a2a_protocol import make_message, send_message
from project.memory.session_memory import SessionMemory
from project.core.observability import log_event

class Planner:
    def __init__(self, session_store: SessionMemory):
        self.session_store = session_store

    def create_plan(self, user_intent: str, resume_text: str = None, jd_text: str = None) -> Dict[str, Any]:
        plan_id = str(uuid.uuid4())
        tasks = [
            {
                "task_id": str(uuid.uuid4()),
                "task_name": "parse_inputs",
                "instructions": "Parse resume and job description.",
                "inputs": {"resume_text": resume_text, "jd_text": jd_text},
                "expected_schema": "parsed_inputs"
            },
            {
                "task_id": str(uuid.uuid4()),
                "task_name": "match_skills_and_identify_gaps",
                "instructions": "Match skills and identify gaps.",
                "inputs": {},
                "expected_schema": "skill_gap_report"
            },
            {
                "task_id": str(uuid.uuid4()),
                "task_name": "generate_rewrites_and_interview_questions",
                "instructions": "Generate resume rewrites and interview questions.",
                "inputs": {},
                "expected_schema": "rewrites_and_questions"
            }
        ]
        plan = {"plan_id": plan_id, "tasks": tasks, "intent": user_intent}
        self.session_store.set("active_plan", plan)
        log_event("planner.plan_created", {"plan_id": plan_id})

        for t in tasks:
            msg = make_message("planner", "worker", self.session_store.session_id, "task", t)
            send_message("worker_queue", msg)

        return plan

    def handle_status_update(self, message: Dict[str, Any]):
        log_event("planner.status_update", message)
        return True
