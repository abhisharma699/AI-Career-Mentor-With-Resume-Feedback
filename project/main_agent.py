from project.memory.session_memory import SessionMemory
from project.agents.planner import Planner
from project.agents.worker import Worker
from project.agents.evaluator import Evaluator
from project.core.a2a_protocol import send_message, receive_message

class MainAgent:
    def __init__(self):
        self.session = SessionMemory()
        self.planner = Planner(self.session)
        self.worker = Worker(self.session)
        self.evaluator = Evaluator(self.session)

    def handle_message(self, user_input: str) -> dict:
        sample_resume = """John Doe
Skills: Python, SQL, Machine Learning
- Built ETL pipelines using Python and BigQuery
- Improved model accuracy by 5% using feature engineering
"""
        sample_jd = """Senior ML Engineer
Required Skills: Python, Machine Learning, SQL
"""

        plan = self.planner.create_plan(user_input, sample_resume, sample_jd)

        # Worker queue
        while True:
            m = receive_message("worker_queue")
            if not m:
                break
            send_message("worker_queue", m)
            self.worker.listen_and_execute_once()

        # Evaluator queue
        while True:
            m = receive_message("evaluator_queue")
            if not m:
                break
            send_message("evaluator_queue", m)
            self.evaluator.listen_and_evaluate_once()

        return {
            "response": {
                "plan": plan,
                "outputs": self.session.get("last_worker_output", {}),
                "evaluation_audit": self.session.audit
            }
        }

def run_agent(user_input: str):
    agent = MainAgent()
    result = agent.handle_message(user_input)
    return result["response"]
