import streamlit as st
import datetime
import random
import os

# ---------------- PAGE CONFIG ----------------
st.set_page_config(
    page_title="BrandMate AI",
    page_icon="🚀",
    layout="centered"
)

# ---------------- MODERN UI CSS ----------------
st.markdown("""
<style>

/* App background */
.stApp {
    background: linear-gradient(135deg, #667eea, #764ba2);
    font-family: 'Segoe UI', sans-serif;
}

/* Center card */
.block-container {
    max-width: 760px;
    padding: 2.5rem;
    background: rgba(255,255,255,0.96);
    border-radius: 22px;
    box-shadow: 0px 20px 40px rgba(0,0,0,0.25);
}

/* Headings */
h1, h2, h3 {
    color: #1f2937 !important;
    text-align: center;
    font-weight: 800;
}

/* Normal text */
p, span, div {
    color: #374151 !important;
}

/* Buttons */
.stButton > button {
    background: linear-gradient(135deg, #2563eb, #4f46e5);
    color: white !important;
    border-radius: 14px;
    padding: 14px;
    font-size: 16px;
    border: none;
    font-weight: 700;
    transition: 0.3s ease;
}

.stButton > button:hover {
    background: linear-gradient(135deg, #1e40af, #4338ca);
    transform: scale(1.03);
}

/* Inputs */
.stTextInput input, .stSelectbox div {
    background: #111827 !important;
    color: white !important;
    border-radius: 12px;
    padding: 12px;
    border: 1px solid #4b5563;
}

/* Placeholder */
.stTextInput input::placeholder {
    color: #9ca3af !important;
}

/* Labels */
label {
    color: #111827 !important;
    font-weight: 700;
}

/* Sidebar */
.css-1d391kg {
    background: rgba(255,255,255,0.92);
}

/* Success / Info cards */
.stSuccess {
    background: #ecfdf5;
    border-left: 6px solid #10b981;
}

.stInfo {
    background: #eef2ff;
    border-left: 6px solid #6366f1;
}

</style>
""", unsafe_allow_html=True)

# ---------------- DEMO AI FUNCTIONS ----------------

def generate_brand_names(business):
    names = [
        f"{business} Hub",
        f"NextGen {business}",
        f"Smart {business}",
        f"{business} Boost",
        f"{business} World",
        f"{business} Spot",
        f"Elite {business}",
        f"{business} Zone"
    ]
    random.shuffle(names)
    return names[:5]

def generate_logo_ideas():
    return [
        "Minimal logo with rocket 🚀",
        "Growth arrow symbol 📈",
        "Creative spark icon ✨"
    ]

def promotion_ideas(business):
    return [
        f"Run discounts for your {business}",
        "Collaborate with influencers",
        "Show behind-the-scenes reels",
        "Referral rewards"
    ]

def social_media_plan(business):
    return {
        "Instagram":{
            "ideas":[
                f"Reels of {business} process",
                "Customer testimonials"
            ],
            "time":"6 PM – 9 PM"
        },
        "WhatsApp":{
            "ideas":[
                "Broadcast offers",
                "Share updates"
            ],
            "time":"9 AM – 11 AM"
        },
        "Facebook":{
            "ideas":[
                "Post photos",
                "Run giveaways"
            ],
            "time":"1 PM – 4 PM"
        }
    }

# ---------------- SESSION ----------------

if "users" not in st.session_state:
    st.session_state.users = {}

if "logged_in" not in st.session_state:
    st.session_state.logged_in = False

if "page" not in st.session_state:
    st.session_state.page = "home"

if "step" not in st.session_state:
    st.session_state.step = 1

# ---------------- HOME ----------------

if st.session_state.page == "home":

    st.title("🚀 BrandMate AI")

    if os.path.exists("logo.png"):
        st.image("logo.png", width=180)

    st.subheader("Build Your Brand with AI")
    st.write("Generate brand names, logos and marketing ideas instantly.")

    if st.button("Get Started"):
        st.session_state.page = "login"

# ---------------- LOGIN ----------------

elif st.session_state.page == "login" and not st.session_state.logged_in:

    st.title("🔐 Login / Sign Up")

    if st.button("Continue with Google"):
        st.session_state.logged_in = True
        st.session_state.current_user = "GoogleUser"
        if "GoogleUser" not in st.session_state.users:
            st.session_state.users["GoogleUser"] = {"history": [], "reviews": []}
        st.session_state.page = "app"

    st.divider()

    option = st.radio("", ["Sign In", "Sign Up"])

    username = st.text_input("Email / Username")
    password = st.text_input("Password", type="password")

    if option == "Sign Up":
        if st.button("Create Account"):
            st.session_state.users[username] = {
                "password": password,
                "history": [],
                "reviews": []
            }
            st.success("Account created successfully!")

    if option == "Sign In":
        if st.button("Login"):
            if username in st.session_state.users and \
               st.session_state.users[username].get("password") == password:
                st.session_state.logged_in = True
                st.session_state.current_user = username
                st.session_state.page = "app"
            else:
                st.error("Invalid credentials")

# ---------------- MAIN APP ----------------

elif st.session_state.logged_in:

    user = st.session_state.current_user

    st.sidebar.markdown(f"### 👤 {user}")

    if st.sidebar.button("Logout"):
        st.session_state.logged_in = False
        st.session_state.page = "home"
        st.session_state.step = 1

    if st.session_state.step == 1:
        st.title("Welcome to BrandMate")
        if st.button("Start Branding"):
            st.session_state.step = 2

    elif st.session_state.step == 2:
        business = st.text_input("Your Business Type")
        if st.button("Next"):
            st.session_state.business = business
            st.session_state.users[user]["history"].append({
                "business": business,
                "time": str(datetime.datetime.now())[:19]
            })
            st.session_state.step = 3

    elif st.session_state.step == 3:
        st.selectbox("Target Customers",
                     ["Students", "Families", "Professionals", "Kids", "General"])
        if st.button("Next"):
            st.session_state.step = 4

    elif st.session_state.step == 4:
        st.header("🏷 Brand Names")
        for n in generate_brand_names(st.session_state.business):
            st.success(n)
        if st.button("Next"):
            st.session_state.step = 5

    elif st.session_state.step == 5:
        st.header("🎨 Logo Ideas")
        for l in generate_logo_ideas():
            st.info(l)
        if st.button("Next"):
            st.session_state.step = 6

    elif st.session_state.step == 6:
        st.header("📈 Promotion Ideas")
        for p in promotion_ideas(st.session_state.business):
            st.write("•", p)
        if st.button("Next"):
            st.session_state.step = 7

    elif st.session_state.step == 7:
        st.header("📱 Social Media Strategy")
        plan = social_media_plan(st.session_state.business)
        for platform, data in plan.items():
            st.subheader(platform)
            for idea in data["ideas"]:
                st.write("•", idea)
            st.write("Best Time:", data["time"])
        if st.button("Next"):
            st.session_state.step = 8

    elif st.session_state.step == 8:
        st.header("⭐ Customer Reviews")

        with st.form("review"):
            rating = st.slider("Rating", 1, 5)
            feedback = st.text_input("Feedback")
            submit = st.form_submit_button("Submit")

            if submit:
                st.session_state.users[user]["reviews"].append((rating, feedback))
                st.success("Review saved!")

        for r, f in st.session_state.users[user]["reviews"]:
            st.write(f"⭐ {r}/5 — {f}")

        if st.button("Next"):
            st.session_state.step = 9

    elif st.session_state.step == 9:
        st.header("🕘 Your History")
        for h in st.session_state.users[user]["history"]:
            st.write(h["business"], "-", h["time"])

        if st.button("Start New"):
            st.session_state.step = 2