# pages/hand_gesture.py
import streamlit as st
import subprocess
import os
import sys

st.set_page_config(page_title="🖐 Hand Gesture Notepad Controller", layout="centered")
st.title("🖐 Hand Gesture Notepad Controller")

st.markdown("""
Control Notepad with your hand gestures using OpenCV + cvzone!  
- **Raise fingers** → Opens the same number of Notepad windows  
- **Zero fingers** → Closes all Notepads  
- **Press Q** → Exit the camera and close all  
""")

# Path to the standalone script
SCRIPT_PATH = os.path.join(os.path.dirname(__file__), "hand_gesture_script.py")

if st.button("▶️ Start Hand Gesture Controller"):
    st.info("Launching Hand Gesture Notepad Controller... Please check your main screen.")
    python_exec = sys.executable  # Use current Python environment
    subprocess.Popen([python_exec, SCRIPT_PATH])

st.warning("⚠️ This will open a separate window outside Streamlit for camera feed.")
