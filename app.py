from flask import Flask, request, jsonify, send_from_directory
from generator import generate_content, load_model_if_exists
from flask_cors import CORS
import os

app = Flask(__name__, static_folder="../frontend", static_url_path="/")
CORS(app)

# تلاش برای بارگذاری مدل اگر موجود باشه (اختیاری)
MODEL = load_model_if_exists()

@app.route("/")
def index():
    return send_from_directory('../frontend', 'index.html')

@app.route('/static/<path:filename>')
def static_files(filename):
    return send_from_directory('../frontend/static', filename)

@app.route('/api/generate', methods=['POST'])
def api_generate():
    data = request.json or {}
    text = data.get('text', '').strip()
    kind = data.get('kind', 'caption')  # caption/product/title/article
    # اگر متن خالی بود خطا برگردون
    if not text:
        return jsonify({"ok": False, "error": "متن ورودی خالی است."}), 400

    # تولید محتوا (درون generator بررسی میشه که از مدل یا rule-based استفاده کنه)
    output = generate_content(text, kind, model=MODEL)
    return jsonify({"ok": True, "result": output})

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    print("Starting server on port", port)
    app.run(host="0.0.0.0", port=port, debug=True)