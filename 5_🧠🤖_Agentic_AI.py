import streamlit as st
import os
from langchain.agents import initialize_agent, AgentType, tool
from langchain_google_genai import ChatGoogleGenerativeAI
from twilio.rest import Client
from serpapi import GoogleSearch
import urllib.parse
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
import pywhatkit as kit
import time
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
import smtplib

# ==== API KEYS ====
os.environ["GOOGLE_API_KEY"] = "XXXXXXXXXXXXXXXXXXXXXXXXXXXxxxxxxxx"
os.environ["SERPAPI_API_KEY"] = "XXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXxx"

# ==== Twilio ====
TWILIO_SID = "XXXXXXXXXXXXXXXXXXXXXXXXX"
TWILIO_TOKEN = "XXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXX"
TWILIO_NUMBER = "XXXXXXXXXXXXXXXXXXXXXXXx5"
client = Client(TWILIO_SID, TWILIO_TOKEN)

# ==== UI Layout ====
st.set_page_config(page_title="🧐🤖 Agentic AI Toolkit", layout="centered")
st.title("🧐🤖 Agentic AI Toolkit")

submenu = st.sidebar.selectbox("Select Agent", [
    "📞 Call / SMS Agent",
    "📧 Email Agent",
    "🌽 Location Route Agent",
    "🔍 Google Search Agent",
    "💬 WhatsApp Agent"
])

llm = ChatGoogleGenerativeAI(model="gemini-2.5-flash")

# ==== AGENT 1: Call & SMS ====
if submenu == "📞 Call / SMS Agent":
    st.subheader("📧 Describe your Call or SMS Task")
    prompt = st.text_area("Instruction:", "send sms to +919999999999")

    @tool
    def send_sms(number: str) -> str:
        """Send SMS to a given mobile number using Twilio."""
        message = client.messages.create(
            body="Hello from Agentic AI via SMS!",
            from_=TWILIO_NUMBER,
            to=number
        )
        return f"📲 SMS sent to {number} | Message SID: {message.sid}"

    @tool
    def make_call(number: str) -> str:
        """Initiate a call to a given number with a pre-recorded message."""
        call = client.calls.create(
            to=number,
            from_=TWILIO_NUMBER,
            url='https://handler.twilio.com/twiml/EH8541890a30b247c75131c571a3811a90'
        )
        return f"🔊 Call initiated to {number} | Call SID: {call.sid}"

    tools = [send_sms, make_call]
    agent = initialize_agent(tools, llm, agent=AgentType.ZERO_SHOT_REACT_DESCRIPTION, verbose=True, handle_parsing_errors=True)

    if st.button("🚀 Run Call/SMS Agent"):
        with st.spinner("🚀 Executing Call/SMS Agent..."):
            try:
                response = agent.run(prompt)
                st.success("✅ Call/SMS Agent Response:")
                st.write(response)
            except Exception as e:
                st.error(f"❌ Error: {e}")

# ==== AGENT 2: Email Agent ====
elif submenu == "📧 Email Agent":
    st.subheader("📧 Compose Your Email")
    prompt = st.text_area("Enter email content:", "Hello from AI Agent!")

    @tool
    def send_email(prompt: str) -> str:
        """Send an email with provided content."""
        msg = MIMEMultipart()
        msg['From'] = "mananj295@gmail.com"
        msg['To'] = "example@example.com"
        msg['Subject'] = "AI Agent Email"
        msg.attach(MIMEText(prompt, 'plain'))

        with smtplib.SMTP("smtp.gmail.com", 587) as server:
            server.starttls()
            server.login("mananj295@gmail.com", "rknf dfun qcax cwmn")
            server.send_message(msg)
        return "✅ Email sent to example@example.com."

    tools = [send_email]
    agent = initialize_agent(tools, llm, agent=AgentType.ZERO_SHOT_REACT_DESCRIPTION, verbose=True, handle_parsing_errors=True)

    if st.button("✉️ Send Email"):
        with st.spinner("📧 Sending Email via Agent..."):
            try:
                response = agent.run(prompt)
                st.success("✅ Email Agent Response:")
                st.write(response)
            except Exception as e:
                st.error(f"❌ Error: {e}")

# ==== AGENT 3: Location Route Agent ====
elif submenu == "🌽 Location Route Agent":
    st.subheader("🗺️ Location or Map Based Task")
    prompt = st.text_area("Instruction:", "Get the route from Delhi to Jaipur")

    @tool
    def location_route(task: str) -> str:
        """Search directions or route from one place to another using Google Maps link."""
        encoded = urllib.parse.quote_plus(task)
        return f"🌍 Here's your Google Maps route: https://www.google.com/maps/search/{encoded}"

    tools = [location_route]
    agent = initialize_agent(tools, llm, agent=AgentType.ZERO_SHOT_REACT_DESCRIPTION, verbose=True, handle_parsing_errors=True)

    if st.button("🧭 Find Route"):
        with st.spinner("🚗 Fetching route map..."):
            try:
                response = agent.run(prompt)
                st.success("✅ Location Route Agent Response:")
                st.write(response)
            except Exception as e:
                st.error(f"❌ Error: {e}")

# ==== AGENT 4: Google Search Agent ====
elif submenu == "🔍 Google Search Agent":
    st.subheader("🔍 Describe Your Google Search Query")
    prompt = st.text_area("Search for:", "Latest news about AI in 2025")

    @tool
    def search_google(query: str) -> str:
        """Search the internet using SerpAPI and return the first result link."""
        search = GoogleSearch({"q": query, "api_key": os.getenv("SERPAPI_API_KEY")})
        results = search.get_dict()
        if "organic_results" in results:
            return f"🔗 First Result: {results['organic_results'][0]['link']}"
        else:
            return "❌ No results found."

    tools = [search_google]
    agent = initialize_agent(tools, llm, agent=AgentType.ZERO_SHOT_REACT_DESCRIPTION, verbose=True, handle_parsing_errors=True)

    if st.button("🌐 Search Google"):
        with st.spinner("🔎 Searching..."):
            try:
                response = agent.run(prompt)
                st.success("✅ Google Search Result:")
                st.write(response)
            except Exception as e:
                st.error(f"❌ Error: {e}")

# ==== AGENT 5: WhatsApp Agent ====
elif submenu == "💬 WhatsApp Agent":
    st.subheader("📤 WhatsApp Message or Media")
    prompt = st.text_area("WhatsApp instruction:", "to: +919999888877\nHello, this is a test message!")

    @tool
    def whatsapp_agent_tool(task: str) -> str:
        """Send WhatsApp messages or media using PyWhatKit or Selenium."""
        try:
            lines = task.strip().split("\n", 1)
            if "to:" in lines[0].lower():
                number = lines[0].split(":", 1)[1].strip()
                message = lines[1].strip() if len(lines) > 1 else "Hello from AI Agent 👋"

                now = time.localtime()
                hour = now.tm_hour
                minute = now.tm_min + 2

                kit.sendwhatmsg(number, message, hour, minute, wait_time=10)
                return f"✅ Message scheduled to {number}"
            else:
                return "❌ Please provide valid input starting with 'to: +91...'"
        except Exception as e:
            return f"❌ Failed to send: {e}"

    tools = [whatsapp_agent_tool]
    agent = initialize_agent(tools, llm, agent=AgentType.ZERO_SHOT_REACT_DESCRIPTION, verbose=True, handle_parsing_errors=True)

    if st.button("💬 Run WhatsApp Agent"):
        with st.spinner("📲 Sending via WhatsApp..."):
            try:
                response = agent.run(prompt)
                st.success("✅ WhatsApp Agent Result:")
                st.write(response)
            except Exception as e:
                st.error(f"❌ Error: {e}")
