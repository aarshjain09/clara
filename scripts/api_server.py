from flask import Flask, jsonify
import subprocess
import os

app = Flask(__name__)

PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

@app.route("/run-demo", methods=["POST"])
def run_demo():
    subprocess.run(["python", "scripts/batch_runner.py"], cwd=PROJECT_ROOT)
    return jsonify({"status": "demo pipeline executed"})

@app.route("/run-onboarding", methods=["POST"])
def run_onboarding():
    subprocess.run(["python", "scripts/onboarding_runner.py"], cwd=PROJECT_ROOT)
    return jsonify({"status": "onboarding pipeline executed"})

if __name__ == "__main__":
    app.run(port=5000)