def parse_resume(text: str):
    lines = [l.strip() for l in text.splitlines() if l.strip()]
    skills = []
    bullets = []
    for l in lines:
        if "skills:" in l.lower():
            try:
                skills = [s.strip() for s in l.split(":", 1)[1].split(",")]
            except Exception:
                skills = []
        if l.startswith("-"):
            bullets.append(l[1:].strip())
    return {"header": lines[:3], "experience": [{"company": "Company", "title": "Title", "bullets": bullets}], "skills": skills, "education": []}

def parse_jd(text: str):
    lines = [l.strip() for l in text.splitlines() if l.strip()]
    title = lines[0] if lines else "Unknown Role"
    req = []
    for l in lines:
        if "required" in l.lower() or "skills" in l.lower():
            if ":" in l:
                try:
                    req = [s.strip() for s in l.split(":", 1)[1].split(",")]
                except Exception:
                    req = []
    return {"title": title, "required_skills": req, "responsibilities": lines}

def match_skills(resume_skills, jd_skills):
    A = set([x.lower() for x in resume_skills])
    B = set([x.lower() for x in jd_skills])
    return {"overlap": list(A & B), "missing": list(B - A)}

def rewrite_bullet(b, role):
    return [b, f"{b} — improved for {role}" if role else f"{b} — improved"]

def gen_interview_questions(title, skills):
    q = [{"question": f"Why {title}?", "answer_sample": "Explain experience."}]
    for s in skills[:3]:
        q.append({"question": f"Describe a project where you used {s}.", "answer_sample": "STAR format answer."})
    return q
