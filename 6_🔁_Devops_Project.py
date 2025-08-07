import streamlit as st

st.set_page_config(page_title="🛠️ DevOps Projects", layout="centered")

st.title("🛠️ DevOps Projects Showcase")
st.markdown("Explore my hands-on DevOps projects hosted on GitHub.")

# 🚀 Project 1
st.subheader("📌 Project 1: CI/CD Pipeline with GitHub Actions")
st.markdown("""
A complete CI/CD pipeline project demonstrating:
- GitHub Actions for Continuous Integration
- Dockerization of applications
- Deployment strategy

🔗 [View on GitHub](https://github.com/Manan-7773/devops-project-CI-CD-Pipeline-)
""")

st.divider()

# 🧱 Project 2
st.subheader("📌 Project 2: DevOps Microservices Architecture")
st.markdown("""
This project showcases a **microservices-based architecture** with:
- Docker Compose
- NGINX reverse proxy
- Python Flask services

🔗 [View on GitHub](https://github.com/Manan-7773/devops_microservices-main)
""")

# Optional: Add back button
st.divider()
if st.button("🔙 Back to Main Dashboard"):
    st.switch_page("app.py")
