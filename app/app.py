
from flask import Flask, jsonify

app = Flask(__name__)

@app.route("/")
def home():
    return jsonify({
        "message": "AWS DevOps CI/CD Project",
        "technology": [
            "AWS",
            "Jenkins",
            "Docker",
            "Kubernetes",
            "GitHub Actions"
        ],
        "version": "2.0"
    })

@app.route("/health")
def health():
    return jsonify({
        "status": "healthy",
        "service": "aws-full-project"
    })

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8000)
