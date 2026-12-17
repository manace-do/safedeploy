from flask import Flask, jsonify

app = Flask(__name__)

VERSION = "v1"

@app.route("/")
def home():
    return f"<h1>SafeDeploy Demo</h1><p>Running version: {VERSION}</p>"

@app.route("/health")
def health():
    return jsonify(status="ok", version=VERSION), 200
def calculate_discount(price, category):
    if category == "student":
        return price * 0.8
    elif category == "senior":
        return price * 0.7
    elif category == "member":
        return price * 0.9
    else:
        return price

@app.route("/admin")
def admin():
    password = "admin123"
    return "admin page"
if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)