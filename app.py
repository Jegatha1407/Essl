from flask import Flask, request, jsonify, render_template_string
from datetime import datetime
import json

app = Flask(__name__)

attendance_data = []

# ---- ADMS RECEIVE ----
@app.route('/iclock/cdata', methods=['POST', 'GET'])
def receive():
    raw = request.data.decode('utf-8')
    data = {}

    # parse raw format
    for item in raw.split('&'):
        if '=' in item:
            k, v = item.split('=', 1)
            data[k] = v

    print("RAW:", data)

    record = {
        "user_id": data.get("PIN"),
        "time": data.get("Time"),
        "device": data.get("SN"),
        "received_at": str(datetime.now())
    }

    attendance_data.append(record)

    print("SAVED:", record)

    return "OK"

# ---- HANDSHAKE ----
@app.route('/iclock/getrequest', methods=['GET'])
def handshake():
    return "OK"

# ---- API ----
@app.route('/data')
def data():
    return jsonify(attendance_data)

# ---- UI ----
@app.route('/')
def home():
    return render_template_string("""
    <html>
    <head>
    <style>
    body { font-family: Arial; background: linear-gradient(135deg,#a6c1ee,#fbc2eb); }
    table { width:100%; background:white; border-collapse: collapse; }
    th,td { padding:10px; }
    th { background:#6a11cb; color:white; }
    </style>
    </head>
    <body>
    <h2>Live Attendance</h2>
    <table>
    <thead><tr><th>User</th><th>Time</th></tr></thead>
    <tbody id="t"></tbody>
    </table>

    <script>
    setInterval(()=>{
        fetch('/data').then(r=>r.json()).then(d=>{
            let t="";
            d.slice().reverse().forEach(x=>{
                t+=`<tr><td>${x.user_id}</td><td>${x.time}</td></tr>`;
            });
            document.getElementById("t").innerHTML=t;
        });
    },2000);
    </script>
    </body>
    </html>
    """)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=10000)
