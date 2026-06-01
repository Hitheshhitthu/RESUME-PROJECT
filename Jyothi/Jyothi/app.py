
import streamlit as st
import auth
import mocktest
import jobs
import resume_analyser
import training


import sqlite3
import smtplib

import secrets
from email.mime.text import MIMEText


# =====================================================
# CSS
# =====================================================

def load_css():
    with open("style.css") as f:
        st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)


# =====================================================
# PAGE CONFIG
# =====================================================

st.set_page_config(
    page_title="Placement Assistance Portal",
    layout="wide"
)

load_css()


# =====================================================
# DATABASE
# =====================================================

auth.create_table()

conn = sqlite3.connect(
    "users.db",
    check_same_thread=False
)

cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS users (
    email TEXT PRIMARY KEY,
    password TEXT
)
""")

conn.commit()


# =====================================================
# SESSION STATE
# =====================================================

if "logged_in" not in st.session_state:
    st.session_state.logged_in = False

if "user" not in st.session_state:
    st.session_state.user = ""

if "page" not in st.session_state:
    st.session_state.page = "Home"

if "profile_created" not in st.session_state:
    st.session_state.profile_created = False

if "profile_data" not in st.session_state:
    st.session_state.profile_data = {}

if "settings" not in st.session_state:
    st.session_state.settings = {
        "theme": "Light",
        "email_notify": True,
        "job_alerts": True,
        "resume_updates": True,
        "prep_reminders": False
    }


# =====================================================
# CUSTOM CSS
# =====================================================

st.markdown("""
<style>

/* Full App */
.stApp{
    background-color:black;
}

/* Main Width */
.main .block-container{
    max-width:550px !important;
    padding-top:2rem !important;
    padding-bottom:2rem !important;
}

/* Prevent Width Change */
div[data-testid="stHorizontalBlock"]{
    width:100% !important;
}

div[data-testid="column"]{
    width:100% !important;
}

/* Input Width */
[data-baseweb="base-input"]{
    width:100% !important;
    min-width:100% !important;
    max-width:100% !important;
}

[data-baseweb="input"]{
    width:100% !important;
    min-width:100% !important;
    max-width:100% !important;
    background-color:#111 !important;
    border-radius:10px !important;
}

/* Prevent Shrink */
.element-container{
    width:100% !important;
}

/* Heading */
h1{
    text-align:center;
    color:white;
    margin-bottom:30px;
    font-size:25px !important;
}

/* Labels */
label{
    color:white !important;
    font-weight:500;
    font-size:16px !important;
}

/* Text Input */
.stTextInput{
    width:100% !important;
}

/* Input Box */
[data-baseweb="input"] input{
    background-color:#111 !important;
    color:white !important;
    border:none !important;
    outline:none !important;
    height:48px !important;
    font-size:16px !important;
}

/* Eye Icon */
[data-baseweb="input"] button{
    min-width:50px !important;
    width:50px !important;
}

/* Buttons */
div.stButton > button{
    width:220px !important;
    height:48px !important;
    border-radius:10px !important;
    font-size:18px !important;
    font-weight:600 !important;
    background-color:#00c853 !important;
    color:white !important;
    border:none !important;
}

/* Links */
.link{
    color:#00e676;
    text-decoration:underline;
    font-weight:500;
    font-size:17px;
}

/* Bottom Row */
.bottom-row{
    display:flex;
    gap:8px;
    margin-top:10px;
    font-size:17px;
}

.bottom-row span{
    color:#ccc;
    text-decoration:underline;
}

/* Success Box */
.success-box{
    background-color:#0f2e16;
    border:1px solid #00c853;
    padding:16px;
    border-radius:12px;
    margin-top:20px;
    color:white;
    text-align:center;
    font-size:16px;
    line-height:1.6;
}
/* Hide Deploy Button & Top Toolbar */
div[data-testid="stToolbar"]{
    display:none !important;
}

/* Hide Main Menu (3 dots) */
#MainMenu{
    visibility:hidden;
}

/* Hide Header */
header{
    visibility:hidden;
}

/* Hide Footer */
footer{
    visibility:hidden;
}

/* Hide Streamlit Decoration */
[data-testid="stDecoration"]{
    display:none !important;
}


</style>
""", unsafe_allow_html=True)
# =====================================================
# FUNCTIONS
# =====================================================

def register_user(email, password):

    cursor.execute(
        "SELECT * FROM users WHERE email=?",
        (email,)
    )

    user = cursor.fetchone()

    if user:
        return False

    cursor.execute(
        "INSERT INTO users VALUES (?, ?)",
        (email, password)
    )

    conn.commit()

    return True


def login_user(email, password):

    cursor.execute(
        "SELECT * FROM users WHERE email=? AND password=?",
        (email, password)
    )

    user = cursor.fetchone()

    return user


def reset_password(email, new_password):

    cursor.execute(
        "UPDATE users SET password=? WHERE email=?",
        (new_password, email)
    )

    conn.commit()


def user_exists(email):

    cursor.execute(
        "SELECT * FROM users WHERE email=?",
        (email,)
    )

    user = cursor.fetchone()

    return user


# =====================================================
# EMAIL CONFIG
# =====================================================

SENDER_EMAIL = "nadikattujyothi@gmail.com"
SENDER_PASSWORD = "xtnf xhwb yctt troo"


# =====================================================
# QUERY PARAMS
# =====================================================

page = st.query_params.get(
    "page",
    "login"
)

if st.session_state.logged_in:
    page = "dashboard"


# =====================================================
# LOGIN PAGE
# =====================================================

if page == "login":

    st.title("🔐 Login")

    email = st.text_input(
        "Email",
        key="login_email"
    )

    password = st.text_input(
        "Password",
        type="password",
        key="login_password"
    )

    # LOGIN + FORGOT PASSWORD SAME ROW
    col1, col2 = st.columns([3,2])

    with col1:

        if st.button("Login"):

            if login_user(email, password):

                # STORE LOGIN STATUS
                st.session_state.logged_in = True

                # STORE USER EMAIL
                st.session_state.user = email

                # OPEN HOME PAGE
                st.session_state.page = "Home"

                st.toast(
                    "Login Successful ✅"
                )

                st.success(
                    "Welcome Back!"
                )

                # REFRESH APP
                st.rerun()

            else:

                st.error(
                    "Invalid Credentials"
                )

    with col2:

        st.markdown("""
<div style="
text-align:right;
padding-top:14px;
">
    <a href="?page=forgot" class="link">
        Forgot Password?
    </a>
</div>
""", unsafe_allow_html=True)

    # CREATE ACCOUNT
    st.markdown("""
<div class="bottom-row">

<span>Don't have an account?</span>

<a href="?page=register" class="link">
    Create Account
</a>

</div>
""", unsafe_allow_html=True)


# =====================================================
# REGISTER PAGE
# =====================================================

elif page == "register":

    st.title("📝 Create Account")

    new_email = st.text_input(
        "Email",
        key="register_email"
    )

    new_password = st.text_input(
        "Password",
        type="password",
        key="register_password"
    )

    if st.button("Register"):

        if register_user(
            new_email,
            new_password
        ):

            st.toast(
                "Account Created 🎉"
            )

            st.success(
                "Registration Successful ✅"
            )

        else:

            st.error(
                "User already exists"
            )

    st.markdown("""
<br>

<a href="?page=login" class="link">
← Back to Login
</a>
""", unsafe_allow_html=True)


# =====================================================
# FORGOT PASSWORD PAGE
# =====================================================

elif page == "forgot":

    st.title("🔑 Forgot Password")

    reset_email = st.text_input(
        "Enter your email",
        key="forgot_email"
    )

    if st.button("Send Reset Link"):

        if user_exists(reset_email):

            token = secrets.token_urlsafe(16)

            reset_link = f"http://localhost:8501/?page=reset&email={reset_email}&token={token}"

            subject = "Password Reset Request"

            body = f"""
Hello,

Click the link below to reset your password:

{reset_link}

If you did not request this,
please ignore this email.

Thank You
"""

            msg = MIMEText(body)

            msg["Subject"] = subject
            msg["From"] = SENDER_EMAIL
            msg["To"] = reset_email

            try:

                server = smtplib.SMTP(
                    "smtp.gmail.com",
                    587
                )

                server.starttls()

                server.login(
                    SENDER_EMAIL,
                    SENDER_PASSWORD
                )

                server.sendmail(
                    SENDER_EMAIL,
                    reset_email,
                    msg.as_string()
                )

                server.quit()

                st.toast(
                    "Reset Link Sent 📩"
                )

                st.markdown(f"""
<div class="success-box">

<h4 style="color:#00e676;">
Password Reset Link Sent Successfully
</h4>

<p>
We have sent a secure password reset link to:
</p>

<p style="
color:#00e676;
font-weight:bold;
">
{reset_email}
</p>

<p>
Please check your inbox and spam folder.
</p>

</div>
""", unsafe_allow_html=True)

            except Exception as e:

                st.error(f"Error: {e}")

        else:

            st.error(
                "Email not registered"
            )

    st.markdown("""
<br>

<a href="?page=login" class="link">
← Back to Login
</a>
""", unsafe_allow_html=True)


# =====================================================
# RESET PASSWORD PAGE
# =====================================================

elif page == "reset":

    st.title("🔒 Reset Password")

    user_email = st.query_params.get(
        "email",
        ""
    )

    st.text_input(
        "Email",
        value=user_email,
        disabled=True
    )

    new_password = st.text_input(
        "New Password",
        type="password",
        key="new_password"
    )

    if st.button("Update Password"):

        reset_password(
            user_email,
            new_password
        )

        st.toast(
            "Password Updated 🔐"
        )

        st.markdown("""
<div class="success-box">

<h4 style="color:#00e676;">
Password Updated Successfully
</h4>

<p>
Your password has been changed successfully.
</p>

</div>
""", unsafe_allow_html=True)

    st.markdown("""
<br>

<a href="?page=login" class="link">
← Back to Login
</a>
""", unsafe_allow_html=True)


# =====================================================
# DASHBOARD
# =====================================================

else:

    # ================= SIDEBAR =================
    st.sidebar.title("🎓 Placement Portal")
    st.sidebar.write(f"Welcome {st.session_state.user}")
    st.sidebar.markdown("---")
    menu_items = [
        "Home", "Resume Analyser", "Preparation Section",
        "Hiring Section", "Training", "Mock Test","Settings"
    ]
    for item in menu_items:
        if st.session_state.page == item:
            # Active item gets highlight color
            st.sidebar.markdown(f"<div class='sidebar-btn active-menu'>{item}</div>", unsafe_allow_html=True)
        else:
            # Inactive items are clickable
            if st.sidebar.button(item, use_container_width=True):
                st.session_state.page = item
                st.rerun()

# ================= TOP-RIGHT ACCOUNT MENU =================
# ================= TOP-RIGHT ACCOUNT MENU =================
if st.session_state.logged_in:
    top_col1, top_col2 = st.columns([9, 3])  # left wide, right narrow
    with top_col2:
        # Small user icon button
        if st.button("👤", key="account_icon"):
            st.session_state.show_account_menu = not st.session_state.get("show_account_menu", False)

        # Show buttons only when icon is clicked
        if st.session_state.get("show_account_menu", False):
            # Profile button (red)
            if st.button("Profile", key="profile_btn"):
                st.session_state.page = "Profile"
                st.rerun()

            # Logout button (red with power icon)
            if st.button("🔴 Logout", key="logout_btn"):
                st.session_state.logged_in = False
                st.session_state.user = ""
                st.session_state.page = "login"
                st.rerun()




    # =====================================================
    # HOME PAGE
    # =====================================================

    if st.session_state.page == "Home":

        st.markdown("""
        <style>
        .hero {
            background: linear-gradient(90deg, #1e3c72, #2a5298);
            padding: 50px;
            border-radius: 18px;
            color: white;
            text-align: center;
        }

        .hero h1 {
            font-size: 45px;
        }

        .hero p {
            font-size: 18px;
        }
        </style>
        """, unsafe_allow_html=True)

        st.markdown("""
        <div class="hero">
            <h2>🎓 Placement Assistance Portal</h2>
            <p>Build Skills • Crack Interviews • Get Placed 🚀</p>
        </div>
        """, unsafe_allow_html=True)

        st.markdown("---")

        c1, c2, c3, c4 = st.columns(4)

        with c1:
            st.metric("Mock Tests", "25+")

        with c2:
            st.metric("Questions", "100+")

        with c3:
            st.metric("Hiring Updates", "50+")

        with c4:
            st.metric("Access", "24/7")

        st.markdown("---")

        col1, col2 = st.columns(2)

        with col1:
            st.subheader("🚀 Why This Platform?")
            st.success("✔ AI-based learning system")
            st.success("✔ Real interview questions")
            st.success("✔ Resume + Jobs + Training in one place")
            st.success("✔ Skill tracking system")
            st.success("✔ Placement focused design")

        with col2:
            st.subheader("🎯 Your Career Path")
            st.info("Learn Skills → Practice Tests")
            st.info("Build Resume → Apply Jobs")
            st.info("Mock Interviews → Gain Confidence")
            st.info("Get Offers → Get Placed 🚀")
            st.info("Successful Placements")


    # =====================================================
    # RESUME ANALYSER
    # =====================================================

    elif st.session_state.page == "Resume Analyser":
        resume_analyser.show_resume()


    # =====================================================
    # MOCK TEST
    # =====================================================

    elif st.session_state.page == "Mock Test":
        mocktest.main()


    # =====================================================
    # HIRING SECTION
    # =====================================================

    elif st.session_state.page == "Hiring Section":
        jobs.show_jobs()


    # =====================================================
    # TRAINING
    # =====================================================

    elif st.session_state.page == "Training":
        training.main()


    # =====================================================
    # PREPARATION SECTION
    # =====================================================

    elif st.session_state.page == "Preparation Section":

        st.title("Placement Preparation Hub")
        st.write("Prepare for placements with the best resources")


    # =====================================================
    # PROFILE PAGE
    # =====================================================
    elif st.session_state.page == "Profile":
        st.title("🎓 Student Profile Dashboard")
        st.markdown("---")

    # Personal Details
    st.subheader("👤 Personal Details")
    full_name = st.text_input("Full Name", value=st.session_state.profile_data.get("full_name", ""))
    phone = st.text_input("Phone Number", value=st.session_state.profile_data.get("phone", ""))

    # Academic Details
    st.subheader("📚 Academic Details")
    degree = st.text_input("Degree", value=st.session_state.profile_data.get("degree", ""))
    branch = st.text_input("Branch / Specialization", value=st.session_state.profile_data.get("branch", ""))
    college = st.text_input("College / University", value=st.session_state.profile_data.get("college", ""))
    tenth_percentage = st.text_input("10th Percentage", value=st.session_state.profile_data.get("tenth_percentage", ""))
    twelfth_percentage = st.text_input("12th Percentage", value=st.session_state.profile_data.get("twelfth_percentage", ""))
    graduation_percentage = st.text_input("Graduation Percentage", value=st.session_state.profile_data.get("graduation_percentage", ""))

    if st.button("Save Profile"):
        st.session_state.profile_data = {
            "full_name": full_name,
            "phone": phone,
            "degree": degree,
            "branch": branch,
            "college": college,
            "tenth_percentage": tenth_percentage,
            "twelfth_percentage": twelfth_percentage,
            "graduation_percentage": graduation_percentage
        }
        st.success("Profile details saved successfully ✅")





    # =====================================================
    # SETTINGS
    # =====================================================

    elif st.session_state.page == "Settings":

        st.title("⚙️ Settings")
        st.markdown("---")

        st.subheader("🎨 Theme Settings")

        theme = st.radio(
            "Choose Theme:",
            ["Light", "Dark", "System Default"],
            index=["Light", "Dark", "System Default"].index(
                st.session_state.settings.get("theme", "System Default")
            )
        )

        st.session_state.settings["theme"] = theme

        st.markdown("---")

        st.subheader("🔔 Notifications")

        email_notify = st.toggle(
            "Email Notifications",
            value=st.session_state.settings.get("email_notify", False)
        )

        job_alerts = st.toggle(
            "Job Alerts",
            value=st.session_state.settings.get("job_alerts", False)
        )

        resume_updates = st.toggle(
            "Resume Updates",
            value=st.session_state.settings.get("resume_updates", False)
        )

        prep_reminders = st.toggle(
            "Preparation Reminders",
            value=st.session_state.settings.get("prep_reminders", False)
        )

        st.session_state.settings.update({
            "email_notify": email_notify,
            "job_alerts": job_alerts,
            "resume_updates": resume_updates,
            "prep_reminders": prep_reminders
        })

        st.markdown("---")

        if st.button("Save Settings"):
            st.success("Settings saved successfully!")
            
