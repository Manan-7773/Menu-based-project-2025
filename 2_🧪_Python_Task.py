# 2_🧪_Python_Task.py

import streamlit as st
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from twilio.rest import Client
from twilio.twiml.voice_response import VoiceResponse
import pywhatkit
import os
from dotenv import load_dotenv
from instagrapi import Client as InstaClient
import tempfile
import psutil
from googlesearch import search
from PIL import Image, ImageDraw, ImageFont
import cv2
import numpy as np
from io import BytesIO
import requests
from bs4 import BeautifulSoup
from urllib.parse import urljoin
import mediapipe as mp

# ==== Load environment variables ====
load_dotenv()

# ==== Email Config ====
SENDER_EMAIL = "XXXXXXXXXXXXX"
SENDER_PASSWORD = "XXXXXXXXXXXXX"

# ==== Twilio Config ====
TWILIO_ACCOUNT_SID = "XXXXXXXXXXXXXXXXXXXXXXX"
TWILIO_AUTH_TOKEN = "XXXXXXXXXXXXXXXXXXXXXXXxxx"
TWILIO_PHONE_NUMBER = "XXXXXXXXXXXXXX5"
TWILIO_WHATSAPP_FROM = "whatsapp:XXXXXXXXXXXXXx"

# ==== Streamlit Setup ====
st.set_page_config(page_title="📬 Multi-Utility Sender", layout="centered")
st.title("📬 Multi-Utility Sender Dashboard")

# ==== Sidebar Menu ====
choice = st.sidebar.radio("📂 Select a Tool", [
    "📧 Send Email",
    "📱 Send SMS",
    "💬 WhatsApp - pywhatkit",
    "📲 WhatsApp - Twilio",
    "📞 Make Call",
    "📸 Post to Instagram",
    "🔍 Google Search",
    "🧠 Show RAM Usage",
    "🔄 Face Swap (MediaPipe)",
    "🖼️ Image Generator",
    "🌐 Auto Web Scraper"
])

# ==== Features Start Here ====

if choice == "📧 Send Email":
    st.subheader("📧 Send Email")
    receiver_email = st.text_input("Recipient Email")
    subject = st.text_input("Subject")
    message_body = st.text_area("Message", height=200)
    if st.button("Send Email"):
        if not all([receiver_email, subject, message_body]):
            st.warning("⚠️ Fill in all fields.")
        else:
            try:
                msg = MIMEMultipart()
                msg["From"] = SENDER_EMAIL
                msg["To"] = receiver_email
                msg["Subject"] = subject
                msg.attach(MIMEText(message_body, "plain"))
                server = smtplib.SMTP("smtp.gmail.com", 587)
                server.starttls()
                server.login(SENDER_EMAIL, SENDER_PASSWORD)
                server.sendmail(SENDER_EMAIL, receiver_email, msg.as_string())
                server.quit()
                st.success("✅ Email sent successfully!")
            except Exception as e:
                st.error(f"❌ Error: {e}")

elif choice == "📱 Send SMS":
    st.subheader("📱 Send SMS")
    receiver = st.text_input("Receiver Number (with +91)")
    message = st.text_area("Message")
    if st.button("Send SMS"):
        try:
            client = Client(TWILIO_ACCOUNT_SID, TWILIO_AUTH_TOKEN)
            message = client.messages.create(body=message, from_=TWILIO_PHONE_NUMBER, to=receiver)
            st.success("✅ Message sent!")
        except Exception as e:
            st.error(f"❌ Error: {e}")

elif choice == "💬 WhatsApp - pywhatkit":
    st.subheader("💬 WhatsApp via pywhatkit")
    phone = st.text_input("Phone Number (+91...)")
    msg = st.text_area("Message")
    if st.button("Send Now"):
        try:
            pywhatkit.sendwhatmsg_instantly(phone, msg, wait_time=10, tab_close=True)
            st.success("✅ Sent via WhatsApp Web")
        except Exception as e:
            st.error(f"❌ {e}")

elif choice == "📲 WhatsApp - Twilio":
    st.subheader("📲 WhatsApp via Twilio")
    to = st.text_input("To (+91...)")
    msg = st.text_area("Message")
    if st.button("Send"):
        try:
            client = Client(TWILIO_ACCOUNT_SID, TWILIO_AUTH_TOKEN)
            message = client.messages.create(body=msg, from_=TWILIO_WHATSAPP_FROM, to=f"whatsapp:{to}")
            st.success("✅ Sent via Twilio WhatsApp")
        except Exception as e:
            st.error(f"❌ Error: {e}")

elif choice == "📞 Make Call":
    st.subheader("📞 Call Now")
    number = st.text_input("Phone Number (+91...)")
    speech = st.text_area("Message to Speak")
    if st.button("Call"):
        try:
            resp = VoiceResponse()
            resp.say(speech, voice="alice")
            client = Client(TWILIO_ACCOUNT_SID, TWILIO_AUTH_TOKEN)
            call = client.calls.create(twiml=resp, to=number, from_=TWILIO_PHONE_NUMBER)
            st.success("✅ Call started!")
        except Exception as e:
            st.error(f"❌ Error: {e}")

elif choice == "📸 Post to Instagram":
    st.subheader("📸 Post to Instagram")
    username = st.text_input("Username")
    password = st.text_input("Password", type="password")
    caption = st.text_area("Caption")
    image = st.file_uploader("Upload Image", type=["jpg", "jpeg", "png"])
    if st.button("Post"):
        if all([username, password, caption, image]):
            try:
                with tempfile.NamedTemporaryFile(delete=False, suffix=".jpg") as tmp:
                    tmp.write(image.read())
                    temp_path = tmp.name
                cl = InstaClient()
                cl.login(username, password)
                cl.photo_upload(temp_path, caption)
                os.remove(temp_path)
                st.success("✅ Posted to Instagram")
            except Exception as e:
                st.error(f"❌ Error: {e}")

elif choice == "🔍 Google Search":
    st.subheader("🔍 Search Google")
    query = st.text_input("Enter search query")
    if st.button("Search"):
        try:
            results = search(query, num_results=5)
            for i, url in enumerate(results, 1):
                st.markdown(f"{i}. [{url}]({url})")
        except Exception as e:
            st.error(f"❌ Error: {e}")

elif choice == "🧠 Show RAM Usage":
    st.subheader("🧠 RAM Usage")
    ram = psutil.virtual_memory()
    st.metric("Total", f"{ram.total / 1e+9:.2f} GB")
    st.metric("Used", f"{ram.used / 1e+9:.2f} GB")
    st.metric("Available", f"{ram.available / 1e+9:.2f} GB")
    st.metric("Usage %", f"{ram.percent}%")

elif choice == "🔄 Face Swap (MediaPipe)":
    st.subheader("🔄 Face Swap")
    img1 = st.file_uploader("Upload Image 1", type=["jpg", "jpeg", "png"])
    img2 = st.file_uploader("Upload Image 2", type=["jpg", "jpeg", "png"])

    def detect_face(image):
        with mp.solutions.face_mesh.FaceMesh(static_image_mode=True, max_num_faces=1, refine_landmarks=True) as mesh:
            result = mesh.process(cv2.cvtColor(image, cv2.COLOR_BGR2RGB))
            if result.multi_face_landmarks:
                h, w, _ = image.shape
                return [(int(p.x * w), int(p.y * h)) for p in result.multi_face_landmarks[0].landmark]
        return None

    def create_mask(points, shape):
        mask = np.zeros(shape[:2], dtype=np.uint8)
        cv2.fillConvexPoly(mask, cv2.convexHull(np.array(points)), 255)
        return mask

    def swap(img1, img2):
        pts1 = detect_face(img1)
        pts2 = detect_face(img2)
        if not pts1 or not pts2:
            return None, None
        mask1, mask2 = create_mask(pts1, img1.shape), create_mask(pts2, img2.shape)
        f1 = cv2.bitwise_and(img1, img1, mask=mask1)
        f2 = cv2.bitwise_and(img2, img2, mask=mask2)
        x1, y1, w1, h1 = cv2.boundingRect(mask1)
        x2, y2, w2, h2 = cv2.boundingRect(mask2)
        f1_resized = cv2.resize(f1[y1:y1+h1, x1:x1+w1], (w2, h2))
        f2_resized = cv2.resize(f2[y2:y2+h2, x2:x2+w2], (w1, h1))
        img1[y1:y1+h1, x1:x1+w1], img2[y2:y2+h2, x2:x2+w2] = f2_resized, f1_resized
        return img1, img2

    if img1 and img2:
        i1 = cv2.cvtColor(np.array(Image.open(img1)), cv2.COLOR_RGB2BGR)
        i2 = cv2.cvtColor(np.array(Image.open(img2)), cv2.COLOR_RGB2BGR)
        out1, out2 = swap(i1, i2)
        if out1 is not None:
            st.image([cv2.cvtColor(out1, cv2.COLOR_BGR2RGB), cv2.cvtColor(out2, cv2.COLOR_BGR2RGB)],
                     caption=["Swapped Image 1", "Swapped Image 2"])

elif choice == "🖼️ Image Generator":
    st.subheader("🎨 Draw Shapes on Canvas")
    w = st.slider("Canvas Width", 100, 1000, 400)
    h = st.slider("Canvas Height", 100, 1000, 400)
    bg = st.color_picker("BG Color", "#ffffff")
    shape = st.selectbox("Shape", ["Circle", "Rectangle", "Square", "Triangle", "Parallelogram"])
    color = st.color_picker("Shape Color", "#ff0000")
    x1 = st.slider("X1", 0, w, 50)
    y1 = st.slider("Y1", 0, h, 50)
    x2 = st.slider("X2", 0, w, 200)
    y2 = st.slider("Y2", 0, h, 200)
    if st.checkbox("Add Text?"):
        txt = st.text_input("Text", "Hello")
        txt_color = st.color_picker("Text Color", "#000000")
        tx = st.slider("Text X", 0, w, 10)
        ty = st.slider("Text Y", 0, h, 10)
    else:
        txt, txt_color, tx, ty = None, None, None, None

    def draw_img():
        img = Image.new("RGB", (w, h), bg)
        d = ImageDraw.Draw(img)
        if shape == "Circle":
            d.ellipse([x1, y1, x2, y2], fill=color)
        elif shape == "Rectangle":
            d.rectangle([x1, y1, x2, y2], fill=color)
        elif shape == "Square":
            side = min(abs(x2 - x1), abs(y2 - y1))
            d.rectangle([x1, y1, x1 + side, y1 + side], fill=color)
        elif shape == "Triangle":
            d.polygon([(x1, y2), ((x1 + x2) // 2, y1), (x2, y2)], fill=color)
        elif shape == "Parallelogram":
            d.polygon([(x1 + 50, y1), (x2 + 50, y1), (x2, y2), (x1, y2)], fill=color)
        if txt:
            try:
                font = ImageFont.truetype("arial.ttf", 20)
            except:
                font = ImageFont.load_default()
            d.text((tx, ty), txt, fill=txt_color, font=font)
        return img

    if st.button("🎨 Generate"):
        im = draw_img()
        st.image(im, caption="Your Design")
        im.save("generated_img.png")
        st.success("✅ Image saved")

elif choice == "🌐 Auto Web Scraper":
    st.subheader("🌐 Auto Web Scraper")
    st.markdown("Paste a website URL. This app will auto-scrape content across paginated links.")
    url = st.text_input("Enter Starting URL", "https://quotes.toscrape.com/")
    if st.button("🚀 Scrape"):
        data, current = [], url
        with st.spinner("🔍 Scraping..."):
            try:
                pages = 0
                while True:
                    r = requests.get(current)
                    s = BeautifulSoup(r.text, "html.parser")
                    for tag in s.find_all(["h1", "h2", "p", "li"]):
                        text = tag.get_text(strip=True)
                        if text:
                            data.append(text)
                    pages += 1
                    nxt = s.find("li", class_="next")
                    if nxt and nxt.a:
                        current = urljoin(current, nxt.a["href"])
                    else:
                        break
                st.success(f"✅ Scraped {len(data)} items from {pages} pages.")
                st.download_button("📥 Download as TXT", "\n".join(data), file_name="scraped_data.txt")
            except Exception as e:
                st.error(f"❌ Error: {e}")
