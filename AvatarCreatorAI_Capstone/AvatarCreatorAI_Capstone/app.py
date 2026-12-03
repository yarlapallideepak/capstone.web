
from flask import Flask, jsonify, render_template, request
from datetime import datetime, timezone
from supabase import create_client
from dotenv import load_dotenv
import os

# ==========================================
# 1. LOAD ENVIRONMENT VARIABLES
# ==========================================

load_dotenv()

# ==========================================
# 2. INITIALIZE FLASK APPLICATION
# ==========================================

app = Flask(__name__)
app.config["JSON_SORT_KEYS"] = False

APP_NAME = "AvatarCreator AI"
APP_VERSION = "2.2.0"

# ==========================================
# 3. SUPABASE CONFIGURATION
# ==========================================

SUPABASE_URL = os.getenv("SUPABASE_URL")
SUPABASE_KEY = os.getenv("SUPABASE_KEY")

supabase = None

if SUPABASE_URL and SUPABASE_KEY:
    try:
        supabase = create_client(
            SUPABASE_URL,
            SUPABASE_KEY
        )
        print("Supabase connected successfully!")

    except Exception:
        app.logger.exception(
            "Supabase initialization failed"
        )
else:
    print("Warning: Supabase credentials are missing.")


# ==========================================
# 4. AVATAR PRESETS
# ==========================================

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


# ==========================================
# 5. HOME PAGE
# ==========================================

@app.route("/", methods=["GET"])
def index():
    return render_template("index.html")


# ==========================================
# 6. HEALTH CHECK API
# ==========================================

@app.route("/api/health", methods=["GET"])
def health():

    return jsonify({
        "success": True,
        "status": "running",
        "app": APP_NAME,
        "version": APP_VERSION,
        "supabase_configured": supabase is not None,
        "timestamp": datetime.now(timezone.utc).isoformat()
    })


# ==========================================
# 7. GET ALL AVATAR PRESETS
# ==========================================

@app.route("/api/presets", methods=["GET"])
def get_presets():

    return jsonify({
        "success": True,
        "count": len(PRESETS),
        "presets": PRESETS
    })


# ==========================================
# 8. GET INDIVIDUAL PRESET
# ==========================================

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


# ==========================================
# 9. SUBMIT FEEDBACK TO SUPABASE
# ==========================================

@app.route("/api/feedback", methods=["POST"])
def feedback():

    payload = request.get_json(silent=True) or {}

    message = str(
        payload.get("message", "")
    ).strip()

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

        supabase.table("feedback").insert({
            "message": message or None,
            "rating": rating
        }).execute()

        return jsonify({
            "success": True,
            "message": "Feedback saved successfully!",
            "received_at": datetime.now(
                timezone.utc
            ).isoformat()
        }), 201

    except Exception:
        app.logger.exception(
            "Feedback storage failed"
        )

        return jsonify({
            "success": False,
            "error": "Unable to save feedback."
        }), 500


# ==========================================
# 10. SAVE AVATAR TO SUPABASE
# ==========================================

@app.route("/api/avatars", methods=["POST"])
def save_avatar():

    if supabase is None:
        return jsonify({
            "success": False,
            "error": "Supabase is not configured."
        }), 503

    payload = request.get_json(silent=True) or {}

    name = str(
        payload.get("name", "")
    ).strip()

    preset = str(
        payload.get("preset", "")
    ).strip()

    avatar_url = str(
        payload.get("avatar_url", "")
    ).strip()

    if not name or not preset:
        return jsonify({
            "success": False,
            "error": "Avatar name and preset are required."
        }), 400

    if len(name) > 100:
        return jsonify({
            "success": False,
            "error": "Avatar name must be under 100 characters."
        }), 400

    if not any(
        item["id"] == preset for item in PRESETS
    ):
        return jsonify({
            "success": False,
            "error": "Invalid avatar preset."
        }), 400

    if avatar_url and not avatar_url.startswith("https://"):
        return jsonify({
            "success": False,
            "error": "Avatar URL must use HTTPS."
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
        app.logger.exception(
            "Avatar saving failed"
        )

        return jsonify({
            "success": False,
            "error": "Unable to save avatar."
        }), 500


# ==========================================
# 11. GET SAVED AVATARS
# ==========================================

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
            "count": len(result.data),
            "avatars": result.data
        })

    except Exception:
        app.logger.exception(
            "Avatar retrieval failed"
        )

        return jsonify({
            "success": False,
            "error": "Unable to retrieve avatars."
        }), 500


# ==========================================
# 12. DELETE SAVED AVATAR
# ==========================================

@app.route(
    "/api/avatars/<int:avatar_id>",
    methods=["DELETE"]
)
def delete_avatar(avatar_id):

    if supabase is None:
        return jsonify({
            "success": False,
            "error": "Supabase is not configured."
        }), 503

    try:

        result = (
            supabase.table("avatars")
            .delete()
            .eq("id", avatar_id)
            .execute()
        )

        if not result.data:
            return jsonify({
                "success": False,
                "error": "Avatar not found."
            }), 404

        return jsonify({
            "success": True,
            "message": "Avatar deleted successfully."
        })

    except Exception:
        app.logger.exception(
            "Avatar deletion failed"
        )

        return jsonify({
            "success": False,
            "error": "Unable to delete avatar."
        }), 500


# ==========================================
# 13. CUSTOM ERROR HANDLERS
# ==========================================

@app.errorhandler(404)
def not_found(error):

    return jsonify({
        "success": False,
        "error": "The requested page or API endpoint was not found."
    }), 404


@app.errorhandler(500)
def server_error(error):

    return jsonify({
        "success": False,
        "error": "An internal server error occurred."
    }), 500


# ==========================================
# 14. APPLICATION ENTRY POINT
# ==========================================

if __name__ == "__main__":

    port = int(os.environ.get("PORT", 5001))

    print("===================================")
    print(f"{APP_NAME} is starting...")
    print(f"Port: {port}")
    print(
        f"Supabase: {'Connected' if supabase else 'Not configured'}"
    )
    print("===================================")

    app.run(
        host="0.0.0.0",
        port=port,
        debug=False,
        use_reloader=False
    )
