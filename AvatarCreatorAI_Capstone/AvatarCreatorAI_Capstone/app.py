
from flask import Flask, jsonify, render_template, request
from datetime import datetime, timezone
from supabase import create_client
from dotenv import load_dotenv
import os

# Load environment variables
load_dotenv()

# Initialize Flask application
app = Flask(__name__)
app.config["JSON_SORT_KEYS"] = False

# Supabase configuration
SUPABASE_URL = os.getenv("SUPABASE_URL")
SUPABASE_KEY = os.getenv("SUPABASE_KEY")

supabase = None

if SUPABASE_URL and SUPABASE_KEY:
    try:
        supabase = create_client(SUPABASE_URL, SUPABASE_KEY)
        print("Supabase connected successfully!")
    except Exception as e:
        print("Supabase connection error:", str(e))


# Avatar presets
PRESETS = [
    {
        "id": "studio",
        "name": "Studio Portrait",
        "style": "Minimal",
        "description": "Clean, professional profile portrait"
    },
    {
        "id": "pixel",
        "name": "Pixel Pop",
        "style": "Playful",
        "description": "Bold colors and a fun creator look"
    },
    {
        "id": "soft",
        "name": "Soft Pastel",
        "style": "Pastel",
        "description": "Gentle colors with a friendly feel"
    },
    {
        "id": "midnight",
        "name": "Midnight Pro",
        "style": "Modern",
        "description": "A sleek, dark, high-contrast avatar"
    },
    {
        "id": "sunrise",
        "name": "Sunrise",
        "style": "Warm",
        "description": "Warm colors with an optimistic vibe"
    },
    {
        "id": "mint",
        "name": "Mint Mode",
        "style": "Fresh",
        "description": "Fresh greens and a crisp look"
    }
]


# Home page
@app.route("/", methods=["GET"])
def index():
    return render_template("index.html")


# Health check API
@app.route("/api/health", methods=["GET"])
def health():
    return jsonify({
        "status": "ok",
        "app": "AvatarCreator AI",
        "version": "2.0.0",
        "supabase_configured": supabase is not None,
        "timestamp": datetime.now(timezone.utc).isoformat()
    })


# Get all avatar presets
@app.route("/api/presets", methods=["GET"])
def get_presets():
    return jsonify({
        "success": True,
        "count": len(PRESETS),
        "presets": PRESETS
    })


# Get a specific avatar preset
@app.route("/api/presets/<preset_id>", methods=["GET"])
def get_preset(preset_id):
    preset = next(
        (item for item in PRESETS if item["id"] == preset_id),
        None
    )

    if preset is None:
        return jsonify({
            "success": False,
            "error": "Avatar preset not found"
        }), 404

    return jsonify({
        "success": True,
        "preset": preset
    })


# Submit feedback and save to Supabase
@app.route("/api/feedback", methods=["POST"])
def feedback():
    payload = request.get_json(silent=True) or {}

    message = str(payload.get("message", "")).strip()
    rating = payload.get("rating")

    if not message and rating is None:
        return jsonify({
            "success": False,
            "error": "Please provide a rating or message."
        }), 400

    if rating is not None:
        try:
            rating = int(rating)
            if rating < 1 or rating > 5:
                raise ValueError
        except (ValueError, TypeError):
            return jsonify({
                "success": False,
                "error": "Rating must be between 1 and 5."
            }), 400

    if supabase is None:
        return jsonify({
            "success": False,
            "error": "Supabase is not configured."
        }), 503

    try:
        result = supabase.table("feedback").insert({
            "message": message,
            "rating": rating
        }).execute()

        return jsonify({
            "success": True,
            "received_at": datetime.now(timezone.utc).isoformat(),
            "message": "Thanks for helping improve AvatarCreator AI."
        }), 201

    except Exception as e:
        app.logger.exception("Feedback storage failed")
        return jsonify({
            "success": False,
            "error": "Unable to save feedback."
        }), 500


# Save avatar information
@app.route("/api/avatars", methods=["POST"])
def save_avatar():
    if supabase is None:
        return jsonify({
            "success": False,
            "error": "Supabase is not configured."
        }), 503

    payload = request.get_json(silent=True) or {}

    name = str(payload.get("name", "")).strip()
    preset = str(payload.get("preset", "")).strip()
    avatar_url = str(payload.get("avatar_url", "")).strip()

    if not name or not preset:
        return jsonify({
            "success": False,
            "error": "Avatar name and preset are required."
        }), 400

    if not any(item["id"] == preset for item in PRESETS):
        return jsonify({
            "success": False,
            "error": "Invalid avatar preset."
        }), 400

    try:
        result = supabase.table("avatars").insert({
            "name": name,
            "preset": preset,
            "avatar_url": avatar_url or None
        }).execute()

        return jsonify({
            "success": True,
            "message": "Avatar saved successfully!",
            "data": result.data
        }), 201

    except Exception:
        app.logger.exception("Avatar storage failed")
        return jsonify({
            "success": False,
            "error": "Unable to save avatar."
        }), 500


# Get saved avatars
@app.route("/api/avatars", methods=["GET"])
def get_avatars():
    if supabase is None:
        return jsonify({
            "success": False,
            "error": "Supabase is not configured."
        }), 503

    try:
        result = (
            supabase.table("avatars")
            .select("*")
            .order("created_at", desc=True)
            .execute()
        )

        return jsonify({
            "success": True,
            "avatars": result.data
        })

    except Exception:
        app.logger.exception("Avatar retrieval failed")
        return jsonify({
            "success": False,
            "error": "Unable to retrieve avatars."
        }), 500


# Custom 404 response
@app.errorhandler(404)
def not_found(error):
    return jsonify({
        "success": False,
        "error": "The requested page or API endpoint was not found."
    }), 404


# Custom 500 response
@app.errorhandler(500)
def server_error(error):
    return jsonify({
        "success": False,
        "error": "An internal server error occurred."
    }), 500


# Application entry point
if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))

    app.run(
        host="0.0.0.0",
        port=port,
        debug=False,
        use_reloader=False
    )
