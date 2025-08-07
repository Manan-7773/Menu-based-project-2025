import streamlit as st
import subprocess
import os

st.set_page_config(page_title="🐍 Python Projects", layout="wide")
st.title("🐍 Python Projects Dashboard")
st.write("Select a Python-powered tool below:")

tool = st.selectbox("Choose a tool", [
    "Select",
    "Docker Manager (SSH)",
    "Linux SSH Manager (Remote)",
    "Local Tool Launcher (Windows)"
])

# --- SSH Command Helper ---
def run_ssh_command(username, ip, command):
    try:
        ssh_cmd = f"ssh {username}@{ip} '{command}'"
        result = subprocess.check_output(ssh_cmd, shell=True, stderr=subprocess.STDOUT, universal_newlines=True)
        return result
    except subprocess.CalledProcessError as e:
        return f"❌ Error: {e.output}"

# --- Docker Tool ---
def docker_manager(username, ip_address):
    st.subheader("🐳 Docker Manager via SSH")
    choice = st.selectbox("Choose Docker action", [
        "Pull Docker Image",
        "Run Docker Container",
        "Stop Docker Container",
        "View Docker Images",
        "Run Custom Docker Command"
    ])

    if choice == "Pull Docker Image":
        image = st.text_input("Enter Image Name to Pull")
        if st.button("Pull"):
            output = run_ssh_command(username, ip_address, f"docker pull {image}")
            st.code(output)

    elif choice == "Run Docker Container":
        image = st.text_input("Enter Image Name to Run")
        if st.button("Run"):
            output = run_ssh_command(username, ip_address, f"docker run -d {image}")
            st.code(output)

    elif choice == "Stop Docker Container":
        container = st.text_input("Enter Container Name/ID to Stop")
        if st.button("Stop"):
            output = run_ssh_command(username, ip_address, f"docker stop {container}")
            st.code(output)

    elif choice == "View Docker Images":
        if st.button("Show Images"):
            output = run_ssh_command(username, ip_address, "docker images")
            st.code(output)

    elif choice == "Run Custom Docker Command":
        command = st.text_input("Enter your Docker command")
        if st.button("Execute"):
            output = run_ssh_command(username, ip_address, command)
            st.code(output)

# --- Linux Tool ---
def linux_manager(username, ip_address):
    st.subheader("🖥️ Linux SSH Manager")
    choice = st.selectbox("Choose Linux action", [
        "Run date",
        "Install using yum",
        "Create directory",
        "Create file",
        "Create user",
        "Change password",
        "Run custom command"
    ])

    if choice == "Run date":
        if st.button("Run"):
            output = run_ssh_command(username, ip_address, "date")
            st.code(output)

    elif choice == "Install using yum":
        pkg = st.text_input("Enter package name")
        if st.button("Install"):
            output = run_ssh_command(username, ip_address, f"yum install -y {pkg}")
            st.code(output)

    elif choice == "Create directory":
        dirname = st.text_input("Enter directory name")
        if st.button("Create"):
            output = run_ssh_command(username, ip_address, f"mkdir {dirname}")
            st.code(output)

    elif choice == "Create file":
        filename = st.text_input("Enter file name")
        if st.button("Create"):
            output = run_ssh_command(username, ip_address, f"touch {filename}")
            st.code(output)

    elif choice == "Create user":
        new_user = st.text_input("Enter new username")
        if st.button("Add User"):
            output = run_ssh_command(username, ip_address, f"adduser {new_user}")
            st.code(output)

    elif choice == "Change password":
        user_pass = st.text_input("Enter username to change password")
        if st.button("Change Password"):
            output = run_ssh_command(username, ip_address, f"passwd {user_pass}")
            st.code(output)

    elif choice == "Run custom command":
        command = st.text_input("Enter your Linux command")
        if st.button("Execute"):
            output = run_ssh_command(username, ip_address, command)
            st.code(output)

# --- Local Tools ---
def local_tool_launcher():
    st.subheader("🛠️ Local Tool Launcher")
    choice = st.selectbox("Choose Local Tool", [
        "Open or Create file in Notepad",
        "Open Jupyter Notebook",
        "Open/Create file in VS Code",
        "Create Folder",
        "Open Paint",
        "Open Website in Chrome"
    ])

    if choice == "Open or Create file in Notepad":
        filename = st.text_input("Enter file name")
        if st.button("Open in Notepad"):
            os.system(f"notepad {filename}")
            st.success(f"{filename} opened in Notepad")

    elif choice == "Open Jupyter Notebook":
        if st.button("Open Jupyter"):
            os.system("jupyter notebook")
            st.success("Jupyter launched")

    elif choice == "Open/Create file in VS Code":
        file = st.text_input("Enter file name")
        if st.button("Open in VS Code"):
            os.system(f"code . {file}")
            st.success(f"{file} opened in VS Code")

    elif choice == "Create Folder":
        folder = st.text_input("Folder name")
        destination = st.text_input("Destination path")
        if st.button("Create Folder"):
            os.system(f"mkdir {destination}/{folder}")
            st.success(f"Folder {folder} created at {destination}")

    elif choice == "Open Paint":
        if st.button("Launch Paint"):
            os.system("mspaint")
            st.success("Paint opened")

    elif choice == "Open Website in Chrome":
        site = st.text_input("Enter website (e.g. example.com)")
        if st.button("Open Website"):
            os.system(f"start chrome https://{site}")
            st.success(f"{site} opened in Chrome")

# === Tool Routing ===
if tool in ["Docker Manager (SSH)", "Linux SSH Manager (Remote)"]:
    username = st.text_input("Enter SSH Username:")
    ip_address = st.text_input("Enter IP Address:")

    if username and ip_address:
        if tool == "Docker Manager (SSH)":
            docker_manager(username, ip_address)
        elif tool == "Linux SSH Manager (Remote)":
            linux_manager(username, ip_address)
    else:
        st.warning("Please provide both SSH username and IP address.")

elif tool == "Local Tool Launcher (Windows)":
    local_tool_launcher()

# === Back to Dashboard Button ===
st.divider()
if st.button("🔙 Back to Main Dashboard"):
    st.switch_page("menu_based_project/menu.py")
