from flask import Flask, render_template, request, jsonify
from deep_translator import GoogleTranslator

app = Flask(__name__)

def translate_to_kannada(text):
    """Translate English text to Kannada."""
    try:
        translator = GoogleTranslator(source='en', target='kn')
        result = translator.translate(text)
        return {"success": True, "translated": result}
    except Exception as e:
        return {"success": False, "error": str(e)}

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/translate", methods=["POST"])
def translate():
    data = request.get_json()
    text = data.get("text", "").strip()

    if not text:
        return jsonify({"success": False, "error": "Please enter some text to translate."})

    if len(text) > 5000:
        return jsonify({"success": False, "error": "Text is too long. Maximum 5000 characters allowed."})

    result = translate_to_kannada(text)
    return jsonify(result)

if __name__ == "__main__":
    app.run(debug=True)
