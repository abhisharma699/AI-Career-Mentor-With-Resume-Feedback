from project.tools.tools import parse_resume, parse_jd, match_skills, rewrite_bullet, gen_interview_questions
from project.core.a2a_protocol import receive_message, send_message, make_message
from project.core.observability import log_event
from project.memory.session_memory import SessionMemory

class Worker:
    def __init__(self, session_store: SessionMemory):
        self.session_store = session_store

    def listen_and_execute_once(self):
        msg = receive_message("worker_queue")
        if not msg:
            return None

        payload = msg["payload"]
        task = payload["task_name"]
        result = {"task_id": payload["task_id"], "status": "completed", "outputs": {}}

        try:
            if task == "parse_inputs":
                resume = parse_resume(payload["inputs"].get("resume_text", ""))
                jd = parse_jd(payload["inputs"].get("jd_text", ""))
                result["outputs"] = {"parsed_resume": resume, "parsed_jd": jd}
                self.session_store.set("last_parsed", result["outputs"])

            elif task == "match_skills_and_identify_gaps":
                parsed = self.session_store.get("last_parsed", {})
                gaps = match_skills(
                    parsed.get("parsed_resume", {}).get("skills", []),
                    parsed.get("parsed_jd", {}).get("required_skills", [])
                )
                result["outputs"] = {"gaps": gaps}

            elif task == "generate_rewrites_and_interview_questions":
                parsed = self.session_store.get("last_parsed", {})
                pr = parsed.get("parsed_resume", {})
                pj = parsed.get("parsed_jd", {})
                rewrites = []

                for exp in pr.get("experience", [])[:1]:
                    for b in exp.get("bullets", [])[:2]:
                        rewrites.append({
                            "original": b,
                            "variants": rewrite_bullet(b, pj.get("title", ""))
                        })

                questions = gen_interview_questions(
                    pj.get("title", ""),
                    pj.get("required_skills", [])
                )
                result["outputs"] = {"rewrites": rewrites, "interview_questions": questions}

        except Exception as e:
            result["status"] = "failed"
            result["outputs"] = {"error": str(e)}

        review_msg = make_message("worker", "evaluator", self.session_store.session_id, "request_review", result)
        send_message("evaluator_queue", review_msg)
        log_event("worker.task_done", result)
        return result
