import io
import base64
from flask import Flask, request, render_template_string
import barcode
from barcode.writer import ImageWriter
import qrcode

app = Flask(__name__)
MAX_ITEMS = 100

TEMPLATE = """
<!DOCTYPE html>
<html>
<head>
    <title>Barcode & QR Studio</title>
    <style>
        * { box-sizing: border-box; margin: 0; padding: 0; font-family: sans-serif; }
        body { padding: 2rem; background: #f4f6f8; }
        .card { background: white; max-width: 500px; margin: 0 auto; padding: 1.5rem; border-radius: 8px; box-shadow: 0 2px 4px rgba(0,0,0,0.1); }
        h1 { margin-bottom: 1rem; color: #1a365d; font-size: 1.5rem; }
        label { display: block; margin: 0.75rem 0 0.25rem; font-weight: bold; }
        input, select, button { width: 100%; padding: 0.5rem; margin-bottom: 0.5rem; border: 1px solid #ccc; border-radius: 4px; }
        button { background: #2b6cb0; color: white; border: none; cursor: pointer; font-weight: bold; }
        button:hover { background: #2c5282; }
        .preview { margin-top: 1.5rem; text-align: center; }
        img { max-width: 100%; height: auto; }
    </style>
</head>
<body>
<div class="card">
    <h1>Barcode & QR Studio</h1>
    <form method="POST">
        <label for="data">Payload / Text</label>
        <input type="text" id="data" name="data" required value="{{ data or '' }}">
        <label for="type">Format</label>
        <select id="type" name="type">
            <option value="qr" {% if ftype == 'qr' %}selected{% endif %}>QR Code</option>
            <option value="code128" {% if ftype == 'code128' %}selected{% endif %}>Code 128 Barcode</option>
        </select>
        <button type="submit">Generate</button>
    </form>
    {% if img_data %}
    <div class="preview">
        <img src="data:image/png;base64,{{ img_data }}" alt="Generated Output">
    </div>
    {% endif %}
</div>
</body>
</html>
"""

@app.route("/", methods=["GET", "POST"])
def index():
    img_data = None
    data = None
    ftype = "qr"
    if request.method == "POST":
        data = request.form.get("data", "").strip()
        ftype = request.form.get("type", "qr")
        if data:
            buf = io.BytesIO()
            if ftype == "qr":
                img = qrcode.make(data)
                img.save(buf, format="PNG")
            else:
                code_cls = barcode.get_barcode_class("code128")
                code = code_cls(data, writer=ImageWriter())
                code.write(buf)
            img_data = base64.b64encode(buf.getvalue()).decode("utf-8")
    return render_template_string(TEMPLATE, img_data=img_data, data=data, ftype=ftype)

if __name__ == "__main__":
    app.run(port=5000, debug=True)

Create shortener.py (LinkPulse URL Shortener running on port 5001):

import string
import random
from flask import Flask, request, redirect, render_template_string, abort

app = Flask(__name__)
URL_MAP = {}
CHARS = string.ascii_letters + string.digits

TEMPLATE = """
<!DOCTYPE html>
<html>
<head>
    <title>LinkPulse URL Shortener</title>
    <style>
        * { box-sizing: border-box; margin: 0; padding: 0; font-family: sans-serif; }
        body { padding: 2rem; background: #f7fafc; }
        .card { background: white; max-width: 500px; margin: 0 auto; padding: 1.5rem; border-radius: 8px; box-shadow: 0 2px 4px rgba(0,0,0,0.1); }
        h1 { margin-bottom: 1rem; color: #234e52; font-size: 1.5rem; }
        input, button { width: 100%; padding: 0.5rem; margin-bottom: 0.75rem; border: 1px solid #cbd5e0; border-radius: 4px; }
        button { background: #319795; color: white; border: none; cursor: pointer; font-weight: bold; }
        button:hover { background: #285e61; }
        .result { margin-top: 1rem; padding: 0.75rem; background: #e6fffa; border: 1px solid #b2f5ea; border-radius: 4px; word-break: break-all; }
    </style>
</head>
<body>
<div class="card">
    <h1>LinkPulse URL Shortener</h1>
    <form method="POST">
        <input type="url" name="url" placeholder="https://example.com" required>
        <button type="submit">Shorten URL</button>
    </form>
    {% if short_url %}
    <div class="result">
        Shortened: <a href="{{ short_url }}" target="_blank">{{ short_url }}</a>
    </div>
    {% endif %}
</div>
</body>
</html>
"""

def generate_code(length=6):
    return "".join(random.choice(CHARS) for _ in range(length))

@app.route("/", methods=["GET", "POST"])
def index():
    short_url = None
    if request.method == "POST":
        original_url = request.form.get("url", "").strip()
        if original_url:
            code = generate_code()
            while code in URL_MAP:
                code = generate_code()
            URL_MAP[code] = original_url
            short_url = request.host_url + code
    return render_template_string(TEMPLATE, short_url=short_url)

@app.route("/<code>")
def direct_redirect(code):
    target = URL_MAP.get(code)
    if target:
        return redirect(target)
    abort(404)

if __name__ == "__main__":
    app.run(port=5001, debug=True)
