from flask import Flask, jsonify, render_template, request
from datetime import datetime, timezone

app = Flask(__name__)

PRESETS = [
    {"id":"studio","name":"Studio Portrait","style":"Minimal","description":"Clean, professional profile portrait"},
    {"id":"pixel","name":"Pixel Pop","style":"Playful","description":"Bold colors and a fun creator look"},
    {"id":"soft","name":"Soft Pastel","style":"Pastel","description":"Gentle colors with a friendly feel"},
    {"id":"midnight","name":"Midnight Pro","style":"Modern","description":"A sleek, dark, high-contrast avatar"},
    {"id":"sunrise","name":"Sunrise","style":"Warm","description":"Warm colors with an optimistic vibe"},
    {"id":"mint","name":"Mint Mode","style":"Fresh","description":"Fresh greens and a crisp look"},
]

@app.get("/")
def index():
    return render_template("index.html")

@app.get("/api/health")
def health():
    return jsonify({"status":"ok", "app":"AvatarCreator AI", "version":"1.0.0"})

@app.get("/api/presets")
def presets():
    return jsonify({"presets": PRESETS})

@app.post("/api/feedback")
def feedback():
    payload = request.get_json(silent=True) or {}
    message = str(payload.get("message", "")).strip()
    rating = payload.get("rating")
    if not message and rating is None:
        return jsonify({"error":"Please provide a rating or message."}), 400
    # Demo endpoint: no personal data is stored.
    return jsonify({"ok":True, "received_at":datetime.now(timezone.utc).isoformat(),
                    "message":"Thanks for helping improve AvatarCreator AI."}), 201

if __name__ == "__main__":
    app.run(debug=True, host="127.0.0.1", port=5000)
