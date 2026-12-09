import sys

import requests

# Usage: python try_api.py   or   python try_api.py https://your-app.onrender.com
base = sys.argv[1] if len(sys.argv) > 1 else "http://127.0.0.1:5000"

for question in ["When does the library open?", "Who won the cricket match?", ""]:
    reply = requests.post(base + "/api/ask", json={"question": question}, timeout=90)
    print(repr(question), "->", reply.status_code, reply.json())
