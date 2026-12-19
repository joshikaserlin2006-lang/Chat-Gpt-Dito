import os

import requests
from flask import Flask, jsonify, render_template, request

from dotenv import load_dotenv

# Load .env from the project folder (next to app.py)
load_dotenv(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".env"))

app = Flask(__name__)

API_KEY = os.environ.get("GEMINI_API_KEY", "")
MODEL_NAME = os.environ.get("MODEL_NAME", "gemini-1.5-flash")
SYSTEM_PROMPT = os.environ.get(
    "SYSTEM_PROMPT",
    "You are a friendly college assistant. Answer questions clearly and helpfully.",
)

# In-memory conversation history, keyed by session id.
chats = {}


def build_contents(history):
    """Convert the stored chat messages into Gemini 'contents' format."""
    contents = []
    for message in history:
        role = "user" if message["role"] == "user" else "model"
        contents.append(
            {
                "role": role,
                "parts": [{"text": message["content"]}],
            }
        )
    return contents


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/api/chat", methods=["POST"])
def chat():
    if not API_KEY:
        return jsonify({"error": "GEMINI_API_KEY is not set. Add it to .env"}), 500

    data = request.get_json(silent=True) or {}
    message = (data.get("message") or "").strip()
    session_id = data.get("session_id") or "default"

    if not message:
        return jsonify({"error": "Message is required"}), 400

    # Store the user's message, then let Gemini answer the last user turn.
    history = chats.setdefault(session_id, [])
    history.append({"role": "user", "content": message})

    try:
        response = requests.post(
            "https://generativelanguage.googleapis.com/v1beta/models/"
            + MODEL_NAME
            + ":generateContent",
            headers={
                "Content-Type": "application/json",
                "x-goog-api-key": API_KEY,
            },
            json={
                "system_instruction": {"parts": [{"text": SYSTEM_PROMPT}]},
                "contents": build_contents(history),
                "generationConfig": {"temperature": 0.7, "maxOutputTokens": 1024},
            },
            timeout=30,
        )
        response.raise_for_status()
        payload = response.json()
        reply = payload["candidates"][0]["content"]["parts"][0]["text"]
    except requests.RequestException:
        return (
            jsonify(
                {
                    "error": "Could not reach the Gemini API. "
                    "Check your internet connection."
                }
            ),
            502,
        )
    except (KeyError, IndexError, TypeError):
        return jsonify({"error": "Unexpected response from the Gemini API."}), 502

    reply = reply.strip()
    # Store the model's reply so the next turn has full context.
    history.append({"role": "model", "content": reply})
    return jsonify({"reply": reply})


if __name__ == "__main__":
    app.run(debug=True, host="0.0.0.0", port=5000)
