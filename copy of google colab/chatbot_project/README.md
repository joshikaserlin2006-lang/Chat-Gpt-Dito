# ChatBot - Gemini Powered College Assistant

A simple ChatGPT-like chatbot built with **HTML/CSS/JS** on the frontend, **Python Flask** on the backend, and the **Gemini API** for AI responses.

## Features

1. Chat with the AI and get answers.
2. Simple ChatGPT-like interface (message bubbles, typing indicator, auto-scroll).
3. Send messages using the **Send** button or the **Enter** key.
4. **New Chat** and **Clear Chat** buttons.
5. Conversation history is maintained on the server (session based), so multi-turn context is preserved.
6. Responsive design (works on desktop and mobile).

## Project Structure

```
chatbot_project/
├── app.py              # Flask backend (calls Gemini API)
├── requirements.txt    # Python dependencies
├── .env                # Gemini API key and model settings
├── templates/
│   └── index.html      # Frontend markup
└── static/
    ├── style.css       # Styling
    └── script.js       # Chat logic (send, Enter key, New/Clear Chat)
```

## How to Install Dependencies

1. Make sure **Python 3.9+** is installed. Check with:
   ```
   python3 --version
   ```
2. Get a free Gemini API key from [Google AI Studio](https://aistudio.google.com/apikey).
3. Create a virtual environment (optional but recommended):
   - Windows: `python -m venv venv` then `venv\Scripts\activate`
   - macOS/Linux: `python3 -m venv venv` then `source venv/bin/activate`
4. Install the Python packages:
   ```
   pip install -r requirements.txt
   ```
   (or `pip3 install -r requirements.txt`)

## How to Run

1. Put your Gemini API key in `.env`:
   ```
   GEMINI_API_KEY=your_key_here
   ```
   (or set the `GEMINI_API_KEY` environment variable)
2. Start the Flask server:
   ```
   python app.py
   ```
3. Open your browser and go to:
   ```
   http://127.0.0.1:5000
   ```

## How It Works

- The frontend (`index.html`, `style.css`, `script.js`) keeps the chat UI: user messages appear right-aligned, bot replies on the left, and a typing indicator shows while waiting.
- On send, the frontend sends the message plus a `session_id` to `POST /api/chat`.
- The Flask backend appends the user message to that session's history and calls the Gemini `generateContent` API with the system prompt and the full history. The returned text is stored as the model's message and sent back to the frontend.
- "New Chat" and "Clear Chat" reset the displayed conversation and start a fresh session on the next message.
