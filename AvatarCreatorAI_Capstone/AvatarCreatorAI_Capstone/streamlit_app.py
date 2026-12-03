
import os
import streamlit as st
from datetime import datetime, timezone
from supabase import create_client
from dotenv import load_dotenv

# ==========================================
# 1. PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="AvatarCreator AI",
    page_icon="🎨",
    layout="wide",
    initial_sidebar_state="expanded"
)

load_dotenv()

# ==========================================
# 2. SUPABASE CONFIGURATION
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

supabase = None

if SUPABASE_URL and SUPABASE_KEY:
    try:
        supabase = create_client(
            SUPABASE_URL,
            SUPABASE_KEY
        )
    except Exception as error:
        st.error(f"Supabase initialization failed: {error}")

# ==========================================
# 3. AVATAR PRESETS
# ==========================================

PRESETS = [
    {
        "id": "studio",
        "name": "Studio Portrait",
        "style": "Minimal",
        "description": "Clean, professional profile portrait",
        "emoji": "📸"
    },
    {
        "id": "pixel",
        "name": "Pixel Pop",
        "style": "Playful",
        "description": "Bold colors and a fun creator look",
        "emoji": "🎮"
    },
    {
        "id": "soft",
        "name": "Soft Pastel",
        "style": "Pastel",
        "description": "Gentle colors with a friendly feel",
        "emoji": "🌸"
    },
    {
        "id": "midnight",
        "name": "Midnight Pro",
        "style": "Modern",
        "description": "A sleek, dark, high-contrast avatar",
        "emoji": "🌙"
    },
    {
        "id": "sunrise",
        "name": "Sunrise",
        "style": "Warm",
        "description": "Warm colors with an optimistic vibe",
        "emoji": "🌅"
    },
    {
        "id": "mint",
        "name": "Mint Mode",
        "style": "Fresh",
        "description": "Fresh greens and a crisp look",
        "emoji": "🍃"
    }
]

# ==========================================
# 4. CUSTOM UI
# ==========================================

st.markdown("""
<style>
.stApp {
    background: linear-gradient(135deg, #101326, #171b35);
    color: white;
}

section[data-testid="stSidebar"] {
    background: #111529;
}

.hero {
    padding: 30px;
    border-radius: 20px;
    background: linear-gradient(120deg, #4936a8, #176f91);
    margin-bottom: 25px;
}

.hero h1 {
    font-size: 42px;
    color: white;
    margin-bottom: 8px;
}

.hero p {
    font-size: 17px;
    color: #e5e7eb;
}

div[data-testid="stMetric"] {
    background: #202744;
    padding: 18px;
    border-radius: 14px;
}

div[data-testid="stForm"] {
    background: #202744;
    padding: 18px;
    border-radius: 15px;
}

.stButton button {
    border-radius: 10px;
    font-weight: bold;
}

</style>
""", unsafe_allow_html=True)

# ==========================================
# 5. SIDEBAR
# ==========================================

st.sidebar.title("🎨 AvatarCreator AI")
st.sidebar.caption("Your AI Avatar Studio")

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
    st.sidebar.success("Supabase Connected")
else:
    st.sidebar.error("Supabase Not Connected")

st.sidebar.caption("Version 2.3.0")

# ==========================================
# 6. DATABASE FUNCTIONS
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

        return True, result.data

    except Exception as error:
        return False, str(error)


def fetch_avatars():
    if supabase is None:
        return []

    try:
        result = (
            supabase.table("avatars")
            .select("*")
            .order("created_at", desc=True)
            .execute()
        )
        return result.data

    except Exception as error:
        st.error(f"Could not load avatars: {error}")
        return []


def remove_avatar(avatar_id):
    if supabase is None:
        return False, "Supabase is not configured."

    try:
        supabase.table("avatars").delete().eq(
            "id", avatar_id
        ).execute()

        return True, "Avatar deleted successfully."

    except Exception as error:
        return False, str(error)


def save_feedback(message, rating):
    if supabase is None:
        return False, "Supabase is not configured."

    try:
        supabase.table("feedback").insert({
            "message": message or None,
            "rating": rating
        }).execute()

        return True, "Feedback saved successfully!"

    except Exception as error:
        return False, str(error)


# ==========================================
# 7. DASHBOARD
# ==========================================

if page == "Dashboard":

    st.markdown("""
    <div class="hero">
        <h1>Welcome to AvatarCreator AI ✨</h1>
        <p>Create, customize and manage your avatar collection
        in one creative studio.</p>
    </div>
    """, unsafe_allow_html=True)

    avatars = fetch_avatars()

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric("Avatar Presets", len(PRESETS))

    with col2:
        st.metric("Saved Avatars", len(avatars))

    with col3:
        st.metric(
            "Database",
            "Connected" if supabase else "Offline"
        )

    st.subheader("Explore Avatar Styles")

    cols = st.columns(3)

    for index, preset in enumerate(PRESETS):
        with cols[index % 3]:
            with st.container(border=True):
                st.markdown(f"## {preset['emoji']}")
                st.subheader(preset["name"])
                st.caption(preset["style"])
                st.write(preset["description"])

    st.info(
        "Select Create Avatar from the sidebar to save "
        "your customized avatar."
    )

# ==========================================
# 8. CREATE AVATAR
# ==========================================

elif page == "Create Avatar":

    st.title("✨ Create Your Avatar")
    st.write("Choose a style and save your avatar details.")

    col1, col2 = st.columns([1, 1])

    with col1:

        with st.form("avatar_form"):

            avatar_name = st.text_input(
                "Avatar Name",
                placeholder="Enter your avatar name"
            )

            selected_preset = st.selectbox(
                "Choose Avatar Style",
                PRESETS,
                format_func=lambda x: (
                    f"{x['emoji']} {x['name']} ({x['style']})"
                )
            )

            avatar_url = st.text_input(
                "Avatar Image URL (optional)",
                placeholder="https://example.com/avatar.png"
            )

            submitted = st.form_submit_button(
                "💾 Save Avatar",
                use_container_width=True
            )

            if submitted:

                if not avatar_name.strip():
                    st.error("Please enter an avatar name.")

                elif len(avatar_name.strip()) > 100:
                    st.error("Avatar name must be under 100 characters.")

                elif avatar_url and not avatar_url.startswith("https://"):
                    st.error("Image URL must start with https://")

                else:
                    success, result = save_avatar(
                        avatar_name.strip(),
                        selected_preset["id"],
                        avatar_url.strip()
                    )

                    if success:
                        st.success("Avatar saved successfully!")
                        st.rerun()
                    else:
                        st.error(result)

    with col2:

        st.subheader("Avatar Preview")

        st.markdown(
            f"""
            <div style="
                background:linear-gradient(135deg,#4936a8,#176f91);
                border-radius:20px;
                padding:45px 20px;
                text-align:center;
                color:white;
            ">
                <div style="font-size:90px;">
                    {selected_preset['emoji']}
                </div>
                <h2>{selected_preset['name']}</h2>
                <p>{selected_preset['description']}</p>
                <p>Style: {selected_preset['style']}</p>
            </div>
            """,
            unsafe_allow_html=True
        )

        st.caption(
            "This is a style preview, not a generated 3D model."
        )

# ==========================================
# 9. MY AVATARS
# ==========================================

elif page == "My Avatars":

    st.title("🗂️ My Avatar Collection")

    if supabase is None:
        st.warning("Connect Supabase to view saved avatars.")

    else:

        avatars = fetch_avatars()

        if not avatars:
            st.info("No saved avatars yet. Create your first avatar!")

        else:

            st.write(f"Total saved avatars: {len(avatars)}")

            for avatar in avatars:

                with st.container(border=True):

                    col1, col2, col3 = st.columns([2, 2, 1])

                    with col1:
                        st.subheader(avatar["name"])
                        st.caption(f"ID: {avatar['id']}")

                    with col2:
                        st.write(f"Preset: {avatar['preset']}")

                        if avatar.get("avatar_url"):
                            st.image(
                                avatar["avatar_url"],
                                width=100
                            )

                    with col3:
                        if st.button(
                            "🗑️ Delete",
                            key=f"delete_{avatar['id']}"
                        ):

                            success, message = remove_avatar(
                                avatar["id"]
                            )

                            if success:
                                st.success(message)
                                st.rerun()
                            else:
                                st.error(message)

# ==========================================
# 10. FEEDBACK
# ==========================================

elif page == "Feedback":

    st.title("💬 Share Your Feedback")

    st.write(
        "Help us improve AvatarCreator AI."
    )

    with st.form("feedback_form"):

        rating = st.slider(
            "Rate your experience",
            min_value=1,
            max_value=5,
            value=5
        )

        message = st.text_area(
            "Your Feedback",
            placeholder="Tell us about your experience..."
        )

        submitted = st.form_submit_button(
            "Submit Feedback",
            use_container_width=True
        )

        if submitted:

            if not message.strip():
                st.error("Please enter your feedback message.")

            elif len(message) > 2000:
                st.error("Feedback must be under 2000 characters.")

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

    st.subheader("Application")

    st.success("Streamlit application is running.")

    st.write({
        "Application": "AvatarCreator AI",
        "Version": "2.3.0",
        "Timestamp": datetime.now(
            timezone.utc
        ).isoformat()
    })

    st.subheader("Supabase")

    if supabase:

        st.success("Supabase client initialized.")

        if st.button("Test Database Connection"):

            try:
                result = (
                    supabase.table("avatars")
                    .select("id")
                    .limit(1)
                    .execute()
                )

                st.success("Database query successful!")

            except Exception as error:
                st.error(f"Database query failed: {error}")

    else:
        st.error("Supabase credentials are missing.")

    st.subheader("Available Features")

    st.write("""
    - Avatar presets
    - Avatar information storage
    - Saved avatar collection
    - Avatar deletion
    - Feedback storage
    - Supabase database integration
    """)

# ==========================================
# 12. FOOTER
# ==========================================

st.divider()

st.markdown(
    "<center>Made with ❤️ using Streamlit and Supabase</center>",
    unsafe_allow_html=True
)
