from flask import Flask, jsonify

app = Flask(__name__)

VERSION = "v1"


@app.route("/")
def home():
    return jsonify(message="Hello from SafeDeploy", version=VERSION)


@app.route("/health")
def health():
    return jsonify(status="ok", version=VERSION)


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)