
import os
import streamlit as st
from datetime import datetime, timezone
from supabase import create_client
from dotenv import load_dotenv

# ==========================================
# 1. CONFIGURATION
# ==========================================

load_dotenv()

st.set_page_config(
    page_title="AvatarCreator AI",
    page_icon="🎨",
    layout="wide",
    initial_sidebar_state="expanded"
)

APP_NAME = "AvatarCreator AI"
APP_VERSION = "3.0.0"

# ==========================================
# 2. SUPABASE CONNECTION
# ==========================================

def get_secret(name):
    try:
        value = st.secrets.get(name)
        if value:
            return value
    except Exception:
        pass

    return os.getenv(name)


SUPABASE_URL = get_secret("SUPABASE_URL")
SUPABASE_KEY = get_secret("SUPABASE_KEY")

@st.cache_resource
def connect_supabase(url, key):
    if not url or not key:
        return None

    try:
        return create_client(url, key)
    except Exception as error:
        st.error(f"Supabase connection failed: {error}")
        return None


supabase = connect_supabase(SUPABASE_URL, SUPABASE_KEY)

# ==========================================
# 3. AVATAR PRESETS
# ==========================================

PRESETS = {
    "studio": {
        "name": "Studio Portrait",
        "style": "Minimal",
        "description": "Clean, professional profile portrait",
        "emoji": "👨‍💼",
        "color": "#64748b"
    },
    "pixel": {
        "name": "Pixel Pop",
        "style": "Playful",
        "description": "Bold colors and a fun creator look",
        "emoji": "🧑‍🎤",
        "color": "#a855f7"
    },
    "soft": {
        "name": "Soft Pastel",
        "style": "Pastel",
        "description": "Gentle colors with a friendly feel",
        "emoji": "🧑‍🎨",
        "color": "#ec4899"
    },
    "midnight": {
        "name": "Midnight Pro",
        "style": "Modern",
        "description": "A sleek, dark, high-contrast avatar",
        "emoji": "🕴️",
        "color": "#334155"
    },
    "sunrise": {
        "name": "Sunrise",
        "style": "Warm",
        "description": "Warm colors with an optimistic vibe",
        "emoji": "🧑‍🚀",
        "color": "#f97316"
    },
    "mint": {
        "name": "Mint Mode",
        "style": "Fresh",
        "description": "Fresh greens and a crisp look",
        "emoji": "🧑‍💻",
        "color": "#10b981"
    }
}

# ==========================================
# 4. CUSTOM CSS
# ==========================================

st.markdown("""
<style>
.stApp {
    background: linear-gradient(135deg, #0f172a, #111827);
    color: white;
}

section[data-testid="stSidebar"] {
    background: #111827;
}

.main-title {
    font-size: 42px;
    font-weight: 800;
    color: #a78bfa;
}

.subtitle {
    color: #cbd5e1;
    font-size: 17px;
}

.avatar-card {
    background: #1e293b;
    border: 1px solid #334155;
    border-radius: 18px;
    padding: 24px;
    text-align: center;
    margin-bottom: 15px;
}

.avatar-emoji {
    font-size: 75px;
}

.status {
    background: #064e3b;
    padding: 12px;
    border-radius: 10px;
    color: #a7f3d0;
}
</style>
""", unsafe_allow_html=True)

# ==========================================
# 5. HELPER FUNCTIONS
# ==========================================

def save_avatar(name, preset, avatar_url):
    if supabase is None:
        return False, "Supabase is not configured."

    try:
        result = supabase.table("avatars").insert({
            "name": name,
            "preset": preset,
            "avatar_url": avatar_url or None
        }).execute()

        return True, "Avatar saved successfully!"

    except Exception as error:
        return False, f"Unable to save avatar: {error}"


def get_avatars():
    if supabase is None:
        return []

    try:
        result = (
            supabase.table("avatars")
            .select("*")
            .order("created_at", desc=True)
            .execute()
        )
        return result.data or []

    except Exception as error:
        st.error(f"Could not retrieve avatars: {error}")
        return []


def delete_avatar(avatar_id):
    if supabase is None:
        return False

    try:
        supabase.table("avatars").delete().eq(
            "id", avatar_id
        ).execute()
        return True

    except Exception as error:
        st.error(f"Delete failed: {error}")
        return False


def save_feedback(message, rating):
    if supabase is None:
        return False, "Supabase is not configured."

    try:
        supabase.table("feedback").insert({
            "message": message or None,
            "rating": rating
        }).execute()

        return True, "Feedback submitted successfully!"

    except Exception as error:
        return False, f"Feedback failed: {error}"


# ==========================================
# 6. SIDEBAR NAVIGATION
# ==========================================

st.sidebar.markdown("# 🎨 AvatarCreator AI")
st.sidebar.caption("AI Avatar Creation Studio")

page = st.sidebar.radio(
    "Navigation",
    [
        "Dashboard",
        "Create Avatar",
        "My Avatars",
        "Feedback",
        "API Status"
    ]
)

st.sidebar.divider()

if supabase:
    st.sidebar.success("Supabase configured")
else:
    st.sidebar.error("Supabase not configured")

st.sidebar.caption(f"Version {APP_VERSION}")

# ==========================================
# 7. DASHBOARD
# ==========================================

if page == "Dashboard":

    st.markdown(
        '<div class="main-title">AvatarCreator AI</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="subtitle">Create and manage your digital avatar studio.</div>',
        unsafe_allow_html=True
    )

    st.write("")

    avatars = get_avatars()

    col1, col2, col3 = st.columns(3)

    col1.metric("Available Styles", len(PRESETS))
    col2.metric("Saved Avatars", len(avatars))
    col3.metric(
        "Database",
        "Connected" if supabase else "Offline"
    )

    st.divider()

    st.subheader("Explore Avatar Styles")

    columns = st.columns(3)

    for index, (preset_id, preset) in enumerate(PRESETS.items()):

        with columns[index % 3]:

            st.markdown(
                f"""
                <div class="avatar-card">
                    <div class="avatar-emoji">{preset['emoji']}</div>
                    <h3>{preset['name']}</h3>
                    <p>{preset['description']}</p>
                    <small>{preset['style']}</small>
                </div>
                """,
                unsafe_allow_html=True
            )

# ==========================================
# 8. CREATE AVATAR
# ==========================================

elif page == "Create Avatar":

    st.title("✨ Create Your Avatar")

    st.write(
        "Choose a style, customize your avatar details, "
        "and save your creation."
    )

    with st.form("avatar_form"):

        avatar_name = st.text_input(
            "Avatar Name",
            placeholder="Enter your avatar name"
        )

        selected_preset = st.selectbox(
            "Choose Avatar Style",
            options=list(PRESETS.keys()),
            format_func=lambda key: PRESETS[key]["name"]
        )

        avatar_url = st.text_input(
            "Avatar Image URL (Optional)",
            placeholder="https://example.com/avatar.png"
        )

        st.form_submit_button(
            "Generate Preview",
            use_container_width=True
        )

    preset = PRESETS[selected_preset]

    st.divider()
    st.subheader("Live Style Preview")

    col1, col2 = st.columns([1, 2])

    with col1:
        st.markdown(
            f"""
            <div class="avatar-card">
                <div class="avatar-emoji">{preset['emoji']}</div>
                <h3>{avatar_name or 'Your Avatar'}</h3>
                <p>{preset['name']}</p>
            </div>
            """,
            unsafe_allow_html=True
        )

    with col2:
        st.write(f"**Style:** {preset['style']}")
        st.write(f"**Description:** {preset['description']}")
        st.write(f"**Preset ID:** {selected_preset}")

        if st.button("Save Avatar", use_container_width=True):

            if not avatar_name.strip():
                st.warning("Please enter an avatar name.")

            elif len(avatar_name.strip()) > 100:
                st.warning("Avatar name must be under 100 characters.")

            elif avatar_url and not avatar_url.startswith("https://"):
                st.warning("Avatar URL must use HTTPS.")

            else:
                success, message = save_avatar(
                    avatar_name.strip(),
                    selected_preset,
                    avatar_url.strip()
                )

                if success:
                    st.success(message)
                else:
                    st.error(message)

# ==========================================
# 9. MY AVATARS
# ==========================================

elif page == "My Avatars":

    st.title("🖼️ My Avatars")

    avatars = get_avatars()

    if not avatars:
        st.info("No saved avatars found yet.")

    else:
        st.write(f"Total saved avatars: {len(avatars)}")

        for avatar in avatars:

            with st.container(border=True):

                col1, col2, col3 = st.columns([1, 3, 1])

                preset = PRESETS.get(
                    avatar.get("preset"),
                    PRESETS["studio"]
                )

                with col1:
                    st.markdown(
                        f"<div class='avatar-emoji'>{preset['emoji']}</div>",
                        unsafe_allow_html=True
                    )

                with col2:
                    st.subheader(avatar.get("name", "Unnamed Avatar"))
                    st.write(preset["name"])
                    st.caption(
                        str(avatar.get("created_at", "Date unavailable"))
                    )

                    if avatar.get("avatar_url"):
                        st.image(
                            avatar["avatar_url"],
                            width=150
                        )

                with col3:
                    if st.button(
                        "Delete",
                        key=f"delete_{avatar['id']}"
                    ):
                        if delete_avatar(avatar["id"]):
                            st.success("Avatar deleted.")
                            st.rerun()

# ==========================================
# 10. FEEDBACK
# ==========================================

elif page == "Feedback":

    st.title("💬 Share Your Feedback")

    with st.form("feedback_form"):

        rating = st.slider(
            "Rate your experience",
            min_value=1,
            max_value=5,
            value=5
        )

        message = st.text_area(
            "Your Feedback",
            placeholder="Tell us what you think..."
        )

        submitted = st.form_submit_button(
            "Submit Feedback",
            use_container_width=True
        )

        if submitted:

            if not message.strip() and rating is None:
                st.warning("Please provide a rating or message.")

            else:
                success, result = save_feedback(
                    message.strip(),
                    rating
                )

                if success:
                    st.success(result)
                else:
                    st.error(result)

# ==========================================
# 11. API / DATABASE STATUS
# ==========================================

elif page == "API Status":

    st.title("⚙️ Application Status")

    st.write(f"**Application:** {APP_NAME}")
    st.write(f"**Version:** {APP_VERSION}")
    st.write(
        f"**Current UTC Time:** "
        f"{datetime.now(timezone.utc).isoformat()}"
    )

    st.divider()

    if supabase:
        st.success("Supabase client initialized.")

        if st.button("Test Database Connection"):

            try:
                supabase.table("avatars").select(
                    "id"
                ).limit(1).execute()

                st.success("Database query successful!")

            except Exception as error:
                st.error(f"Database query failed: {error}")

    else:
        st.error("Supabase credentials are missing.")

    st.info(
        "This application uses Streamlit directly. "
        "It does not start the Flask development server."
    )

# ==========================================
# 12. FOOTER
# ==========================================

st.divider()

st.markdown(
    "<center>🎨 AvatarCreator AI | Built with Streamlit and Supabase</center>",
    unsafe_allow_html=True
)
