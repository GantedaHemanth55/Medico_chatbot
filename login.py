import streamlit as st
import requests

# Streamlit UI for Login
st.title("User Authentication")

backend_url = "http://127.0.0.1:5000"

# Session state to track login status
if "logged_in" not in st.session_state:
    st.session_state["logged_in"] = False
if "show_signup" not in st.session_state:
    st.session_state["show_signup"] = False

if not st.session_state["logged_in"] and not st.session_state["show_signup"]:
    # Login Form
    st.subheader("Login")
    username = st.text_input("Username")
    password = st.text_input("Password", type="password")

    if st.button("Login"):
        response = requests.post(f"{backend_url}/login", json={"username": username, "password": password})
        if response.status_code == 200:
            st.success("Login Successful! Redirecting to Chatbot...")
            st.session_state["logged_in"] = True
            st.session_state["username"] = username
            st.switch_page("pages/medicalchatbot.py")  # Redirect to chatbot page
        else:
            st.error("Invalid Credentials")

    # Signup Button
    if st.button("Signup"):
        st.session_state["show_signup"] = True
        st.rerun()

# Registration Page
if st.session_state["show_signup"]:
    st.subheader("Signup")
    reg_username = st.text_input("New Username")
    reg_email = st.text_input("Email")
    reg_password = st.text_input("New Password", type="password")

    if st.button("Register"):
        response = requests.post(f"{backend_url}/register",
                                 json={"username": reg_username, "email": reg_email, "password": reg_password})
        if response.status_code == 201:
            st.success("Registration Successful! Please Login.")
            st.session_state["show_signup"] = False  # Go back to login
            st.rerun()
        else:
            st.error("Username or Email already exists.")

    # Back to Login Button
    if st.button("Back to Login"):
        st.session_state["show_signup"] = False
        st.rerun()
