# Design

## Flow
1. The browser sends the question to our Flask server.
2. The server checks whether the question is empty or longer than 300 characters.
3. The server searches for the best FAQ section by matching words.
4. If no section is found, reply "I do not know. Please contact the office."
5. If a section is found, check the AI call limit.
6. Ask the AI to answer using only that section.
7. If AI is unavailable, show the FAQ text instead.
8. If AI returns UNKNOWN, show the unknown message.
9. Otherwise, return the AI answer with its FAQ source.

## Files
| File | One job |
|------|---------|
| app.py | Web routes |
| service.py | Decides what to reply |
| faq.py | Reads and searches FAQ sections |
| ai.py | Calls the AI model |
| limiter.py | Limits AI calls |
| data/faq.md | Approved FAQ text |
| templates/index.html | Web page |
| static/style.css | Page design |
| tests/ | Automatic tests |

## Routes
| Route | Method | Gives |
|-------|--------|-------|
| / | GET, POST | Web page |
| /api/ask | POST | JSON response |
| /health | GET | Health status |

## Decisions
- Flask: small and easy to explain.
- Word matching: suitable for a small FAQ.
- AI uses only the selected FAQ section.
- API key is kept in an environment variable.
- No database: the app stores no student data.
- If AI is unavailable, show the FAQ text.

Approved by: Viji S   Date: 23-12-2026
