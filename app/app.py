
from flask import Flask, jsonify, request
from datetime import datetime, timezone

app = Flask(__name__)

incidents = []
incident_counter = 1


@app.route("/", methods=["GET"])
def home():
    return jsonify({
        "application": "OpsTrack",
        "message": "Operations tracking API is running",
        "version": "1.0.0"
    }), 200


@app.route("/health", methods=["GET"])
def health():
    return jsonify({
        "status": "UP",
        "timestamp": datetime.now(timezone.utc).isoformat()
    }), 200


@app.route("/incidents", methods=["POST"])
def create_incident():
    global incident_counter

    data = request.get_json(silent=True) or {}

    if not data.get("title"):
        return jsonify({"error": "Incident title is required"}), 400

    incident = {
        "id": incident_counter,
        "title": data["title"],
        "status": "OPEN",
        "created_at": datetime.now(timezone.utc).isoformat()
    }

    incidents.append(incident)
    incident_counter += 1

    return jsonify(incident), 201


@app.route("/incidents", methods=["GET"])
def get_incidents():
    return jsonify(incidents), 200


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
