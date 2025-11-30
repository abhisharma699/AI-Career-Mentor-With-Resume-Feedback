def chunk_resume(text, max_lines=50):
    ls = [l for l in text.splitlines() if l.strip()]
    return ["\n".join(ls[i:i+max_lines]) for i in range(0, len(ls), max_lines)]

def create_llm_prompt(role, chunks, instructions, schema):
    p = f"Role:{role}\nInstructions:{instructions}\nSchema:{schema}\n"
    for c in chunks[:3]:
        p += c + "\n---\n"
    return p

def truncate_and_format_context(c, max_chars=2000):
    return c[:max_chars]
