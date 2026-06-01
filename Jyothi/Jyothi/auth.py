import streamlit as st


def load_css():
    with open("style.css") as f:
        st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)
        st.set_page_config(
    page_title="Placement Assistance Portal",
    layout="wide"
)

load_css()
import sqlite3
import hashlib

# ================= DATABASE =================
def create_table():
    conn = sqlite3.connect("users.db")
    c = conn.cursor()
    c.execute("""
        CREATE TABLE IF NOT EXISTS users(
            email TEXT PRIMARY KEY,
            password TEXT
        )
    """)
    conn.commit()
    conn.close()


# ================= HASH PASSWORD =================
def hash_password(password):
    return hashlib.sha256(password.encode()).hexdigest()


# ================= REGISTER =================
def register_user(email, password):
    conn = sqlite3.connect("users.db")
    c = conn.cursor()

    try:
        c.execute("INSERT INTO users VALUES (?,?)",
                  (email, hash_password(password)))
        conn.commit()
        return True
    except:
        return False
    finally:
        conn.close()


# ================= LOGIN =================
def login_user(email, password):
    conn = sqlite3.connect("users.db")
    c = conn.cursor()

    c.execute("SELECT * FROM users WHERE email=? AND password=?",
              (email, hash_password(password)))

    data = c.fetchone()
    conn.close()

    return data is not None


# ================= RESET PASSWORD =================
def reset_password(email, new_password):
    conn = sqlite3.connect("users.db")
    c = conn.cursor()

    c.execute("UPDATE users SET password=? WHERE email=?",
              (hash_password(new_password), email))

    conn.commit()
    conn.close()