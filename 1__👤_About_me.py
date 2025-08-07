import streamlit as st
import os
from PIL import Image

# Constants
PROFILE_DIR = "saved_profile"
PROFILE_PATH = os.path.join(PROFILE_DIR, "profile.jpg")

# Page settings
st.set_page_config(page_title="About Me", layout="centered")
st.markdown("<h1 style='text-align: center;'>👤 About Me</h1>", unsafe_allow_html=True)

# Ensure profile directory exists
if not os.path.exists(PROFILE_DIR):
    os.makedirs(PROFILE_DIR)

# Only show uploader if no image saved
if not os.path.exists(PROFILE_PATH):
    uploaded_file = st.file_uploader("Upload your profile picture", type=["jpg", "jpeg", "png"])
    
    if uploaded_file:
        st.image(uploaded_file, width=250, caption="Preview")
        if st.button("Save as my profile picture"):
            img = Image.open(uploaded_file)
            img.save(PROFILE_PATH)
            st.success("✅ Profile picture saved successfully! Please refresh the page.")
else:
    # Display saved image
    st.markdown("<div style='text-align: center; margin-top: 30px;'>", unsafe_allow_html=True)
    st.image(PROFILE_PATH, width=300, caption="Manan Joshi")  # Larger size
    st.markdown("</div>", unsafe_allow_html=True)

    # Info below image
    st.markdown("""
        <div style='text-align: center; margin-top: 10px;'>
            <p style="color: #666; font-size: 18px;">
                #vimaldaga &nbsp; | &nbsp; #linuxworld
            </p>
            <hr style="width: 40%; margin: 20px auto;">
            <p style="font-size: 20px; font-weight: bold;">Team Code: 70</p>
        </div>
    """, unsafe_allow_html=True)
