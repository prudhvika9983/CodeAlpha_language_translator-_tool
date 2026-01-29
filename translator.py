from flask import Flask, render_template, request, jsonify
import requests

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/translate", methods=["POST"])
def translate():
    data = request.json
    text = data["text"]
    source = data["source"]
    target = data["target"]

    url = f"https://api.mymemory.translated.net/get?q={text}&langpair={source}|{target}"

    response = requests.get(url)
    result = response.json()

    translated_text = result["responseData"]["translatedText"]

    return jsonify({"translatedText": translated_text})

if __name__ == "__main__":
    app.run(debug=True)