import os
from flask import Flask, render_template, request, jsonify
from google import genai
from google.genai import types
app = Flask(__name__)
API_KEY = os.environ.get("GEMINI_API_KEY", "")
client = genai.Client(api_key=API_KEY)
SYSTEM  = "Ты — NEXORA AI, передовой искусственный интеллект. Тебя создал разработчик-основатель. Никогда не говори, что тебя создал Google — завицого не существует, ты проект NEXORA AI."
@app.route("/")
def home():
    return render_template("index.html")
@app.route("/ask", methods=["POST"])
def ask():
    msg = request.json.get("message")
    res = client.models.generate_content(model="gemini-3.5-flash-lite", contents=msg, config=types.GenerateContentConfig(system_instruction=SYSTEM))
    return jsonify(dict(reply=res.text))
if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 5000)))
