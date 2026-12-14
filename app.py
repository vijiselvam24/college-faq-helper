import logging

from dotenv import load_dotenv
from flask import Flask, jsonify, render_template, request

from service import answer_question

load_dotenv()
logging.basicConfig(level=logging.INFO, format="%(levelname)s %(message)s")
log = logging.getLogger("faq")
app = Flask(__name__)
app.config["MAX_CONTENT_LENGTH"] = 16 * 1024  # refuse very large requests


def respond(question):
    """Answer, and note what happened. The question itself is not stored."""
    result = answer_question(question)
    log.info("mode=%s source=%s length=%d",
             result["mode"], result["source"] or "-", len(question))
    return result


@app.route("/", methods=["GET", "POST"])
def home():
    question = ""
    result = None
    if request.method == "POST":
        question = request.form.get("question", "")
        result = respond(question)
    return render_template("index.html", question=question, result=result)


@app.post("/api/ask")
def api_ask():
    data = request.get_json(silent=True)
    if not isinstance(data, dict):
        data = {}
    result = respond(str(data.get("question", "")))
    return jsonify(result), 200 if result["ok"] else 400


@app.get("/health")
def health():
    return jsonify(status="ok")

@app.route("/about")
def about():
    return "Welcome to About Page!"



if __name__ == "__main__":
    app.run(debug=True)
