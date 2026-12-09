# College FAQ Helper

Students ask a question. The app answers only from an approved college FAQ,
shows which section it used, and says "I do not know" for anything else.

Live app: https://YOUR-APP-NAME.onrender.com
(A free server sleeps when unused. The first visit can take about a minute.)

## How it works
Browser -> Flask server -> find FAQ section -> AI writes a short answer
from that section only. If the AI is unavailable, the FAQ text is shown.

## Features
- Answers with a source heading
- Safe "I do not know" reply
- Works even when the AI is unavailable
- Input limits and an AI call limit
- JSON API at /api/ask and a health check at /health
- Automatic tests on every push

## Run it on your computer
    python -m venv .venv
    .venv\Scripts\activate          (Mac or Linux: source .venv/bin/activate)
    pip install -r requirements.txt
    python app.py
Open http://127.0.0.1:5000
To use AI answers, copy .env.example to .env and add your own key
(Gemini, or another AI API).

## Test it
    python -m pytest -q

## How we built it
We followed AI-DLC: Inception, Construction, Operations. See the docs folder.
AI use is recorded in docs/ai-use.md.
Tools used: write yours, for example VS Code, Antigravity or AI Studio.

## Limits
- Word matching can pick the wrong section for unusual wording.
- AI answers can be wrong. Important details must be checked.
- The call limit is shared by all visitors.

## My part
Write two or three lines about what YOU built, tested and fixed.
