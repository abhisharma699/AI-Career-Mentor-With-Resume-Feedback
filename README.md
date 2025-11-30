🧠 Multi-Agent AI Career Mentor

A modular, agent-based AI system built using Python that analyzes resumes, identifies skill gaps, generates optimized rewrite suggestions, and prepares interview questions — all using a Planner → Worker → Evaluator architecture.

🚀 Overview

This project demonstrates a fully functional multi-agent framework designed to handle structured career-related tasks using autonomous agents.
It simulates how next-generation AI agents plan tasks, execute workflows, and validate results with human-like reasoning.

The system includes:

Planner Agent → breaks down user intent into tasks

Worker Agent → performs text parsing, skill matching, and content generation

Evaluator Agent → reviews outputs and assigns quality scores

Session Memory → stores task results and evaluation trail

A2A Queue Protocol → message-based communication between agents

Flask API → serves the agent via an endpoint

Colab Notebook → full project generator (multi_agent_full.ipynb)

🧩 Features

✔️ Resume parsing and extraction
✔️ Job description parsing
✔️ Skill gap detection
✔️ Intelligent resume bullet rewrites
✔️ Auto-generated interview questions
✔️ Queue-based multi-agent workflow
✔️ Full observability logging
✔️ Session-based memory tracking
✔️ Standalone API & demo script

🏗 Project Structure
project/
│── agents/
│   ├── planner.py
│   ├── worker.py
│   └── evaluator.py
│
│── tools/
│   └── tools.py
│
│── memory/
│   └── session_memory.py
│
│── core/
│   ├── context_engineering.py
│   ├── observability.py
│   └── a2a_protocol.py
│
│── main_agent.py
│── app.py
│── run_demo.py
│── requirements.txt

🔄 How It Works
1. Planner

Interprets user intent and creates a multi-step plan consisting of:

Parsing input

Matching skills

Generating rewrites & interview prep

2. Worker

Executes tasks:

Resume → JSON

JD → JSON

Skill overlap & gap detection

Improved resume bullet generation

Interview question creation

3. Evaluator

Validates worker outputs and logs quality metrics.

4. MainAgent

Orchestrates end-to-end flow — from user input to final output.

▶️ Running the Project
Run the agent directly
from project.main_agent import run_agent
print(run_agent("Improve my resume for ML roles"))
