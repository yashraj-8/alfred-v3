from flask import Flask, jsonify, render_template_string
import json, os

app = Flask(__name__)
STATE_FILE = "state.json"

HTML = """
<!DOCTYPE html>
<html>
<head>
  <title>ALFRED DASHBOARD</title>
  <style>
    body { background:#111; color:#0f0; font-family: monospace; }
    h1 { color:#0ff; }
    .card { border:1px solid #0f0; padding:10px; margin:10px; }
  </style>
</head>
<body>
<h1>🦇 ALFRED SYSTEM DASHBOARD</h1>
{% for k,v in state.items() %}
  <div class="card"><b>{{k}}</b>: {{v}}</div>
{% endfor %}
</body>
</html>
"""

@app.route("/")
def index():
    if not os.path.exists(STATE_FILE):
        return "Alfred not running."

    with open(STATE_FILE) as f:
        state = json.load(f)

    return render_template_string(HTML, state=state)

if __name__ == "__main__":
    app.run(port=5000, debug=False)