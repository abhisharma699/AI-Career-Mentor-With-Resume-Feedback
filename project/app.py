from flask import Flask, request, jsonify
from project.main_agent import run_agent
print(run_agent("What skills am I missing for this ML job?"))
app = Flask(__name__)

@app.route('/run', methods=['POST'])
def run():
    text = (request.json or {}).get("text", "Hello")
    return jsonify(run_agent(text))

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8080)
