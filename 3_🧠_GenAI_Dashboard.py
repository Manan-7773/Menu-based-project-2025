import streamlit as st
import requests
import datetime
import google.generativeai as genai
import os

st.set_page_config(page_title="🧠 Gen AI Tools", layout="wide")

# Configure Gemini API
genai.configure(api_key="AIzaSyBShC7brApBIeebEAltH24ub8RwkjQIhBM")
gemini_model = genai.GenerativeModel('gemini-2.5-pro')

# ------------------ UI ------------------

st.title("🧠 Gen AI Dashboard")

tab1, tab2 = st.tabs(["🌐 Web Page Generator", "🎭 Roleplay Chatbot (Gemini)"])

# -------------- 🌐 TAB 1: Web Coder ------------------

with tab1:
    st.subheader("🌐 Generate Responsive Web Pages with Gemini")
    st.write("Just describe what type of webpage you want, and Gemini will generate complete HTML, CSS, JS in one file.")

    user_prompt = st.text_input("💬 Describe your webpage (e.g., 'A portfolio site for a graphic designer')")

    if user_prompt and st.button("🚀 Generate Webpage"):
        with st.spinner("Generating..."):
            try:
                system_msg = {
                    "role": "system",
                    "content": """You are a professional front-end web developer.
Generate fully self-contained HTML pages with embedded CSS/JS using <style> and <script>. Do not explain the code, only return valid HTML."""
                }
                user_msg = {"role": "user", "content": user_prompt}
                chat = gemini_model.generate_content([system_msg["content"], user_msg["content"]])

                raw_code = chat.text
                filename = f"webpage_{datetime.datetime.now().strftime('%Y%m%d_%H%M%S')}.html"

                st.download_button(
                    label="💾 Download HTML File",
                    data=raw_code,
                    file_name=filename,
                    mime="text/html"
                )

                st.success("✅ Web page generated!")
                st.markdown("### 🧾 Generated Code")
                st.code(raw_code, language="html")

                st.markdown("### 🌐 Live Preview")
                st.components.v1.html(raw_code, height=500, scrolling=True)

            except Exception as e:
                st.error(f"❌ Error: {e}")

# -------------- 🎭 TAB 2: Roleplay Chatbot ------------------

with tab2:
    st.subheader("🎭 Gemini Roleplay Chatbot")
    st.markdown("Ask Gemini to respond like any character you want.")

    with st.form("roleplay_form"):
        character = st.text_input("🧑 Act like (e.g., Angry Teacher, Funny Coder)", placeholder="e.g., Chill Hacker")
        message = st.text_area("💬 What should they say/do?", height=150, placeholder="Ask something as if you're talking to that character")
        submitted = st.form_submit_button("✨ Generate Response")

    if submitted:
        prompt = f"Act like {character} and respond to: {message}"
        try:
            with st.spinner("Thinking like them..."):
                response = gemini_model.generate_content(prompt)
                st.success("✅ Response Ready!")
                st.markdown("### 🤖 Gemini Says:")
                st.info(response.text)
        except Exception as e:
            st.error("❌ Gemini API failed. Try again later.")

# -------------- 🔙 Back Button ------------------

st.divider()
if st.button("🔙 Back to Main Dashboard"):
    st.switch_page("app.py")
