import os
import logging
from flask import Flask, request, jsonify, render_template
from agents.agent_team import AgentTeam
from tools.session_store import SessionStore

LOG = logging.getLogger("capstone")
logging.basicConfig(level=logging.INFO)

app = Flask(__name__, template_folder="templates", static_folder="static")

# Simple session store (in-memory). For production replace with redis or datastore.
session_store = SessionStore()

# Initialize agent team (ADK-based)
agent_team = AgentTeam(session_store=session_store, config={
    "flight_api": os.environ.get("FLIGHT_API","opensky"),
    "aviationstack_key": os.environ.get("AVIATIONSTACK_KEY","")
})

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/chat', methods=['POST'])
def chat():
    payload = request.json or {}
    session_id = payload.get("session_id") or "anon"
    message = payload.get("message","")
    LOG.info("Incoming message session=%s msg=%s", session_id, message)
    # Save message in session
    session_store.append_message(session_id, {"role":"user","content":message})
    # Ask agent team to handle the request
    response = agent_team.handle_user_message(session_id=session_id, message=message)
    # Save agent response
    session_store.append_message(session_id, {"role":"agent","content":response})
    return jsonify({"reply": response})

if __name__ == '__main__':
    app.run(debug=True)
