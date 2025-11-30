import time, json
def log_event(event, payload):
    ts = time.time()
    print(f"[LOG] {event} {json.dumps({'timestamp': ts, 'payload': payload})}")

def emit_metric(name, value, labels=None):
    print(f"[METRIC] {name} {value} {labels}")
