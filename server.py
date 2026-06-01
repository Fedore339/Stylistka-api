from flask import Flask, request, jsonify
from flask_cors import CORS
import requests, os

app = Flask(__name__)
CORS(app)
KEY = os.environ.get("ANTHROPIC_API_KEY")

@app.route("/generate", methods=["POST"])
def generate():
    r = requests.post("https://api.anthropic.com/v1/messages",
        headers={"x-api-key": KEY, "anthropic-version": "2023-06-01", "content-type": "application/json"},
        json=request.json, timeout=60)
    return r.json(), r.status_code

@app.route("/")
def health():
    return {"status": "ok"}

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 10000)))
