import streamlit as st
import requests
import base64
import os

st.set_page_config(page_title="Full Stack Projects", layout="wide")
st.title("🌐 Full Stack Projects Dashboard")

tool = st.selectbox("Choose a tool", [
    "Select",
    "📍 Show My Location on Google Maps",
    "📩 Twilio SMS Sender",
    "💬 WhatsApp Web Messenger",
    "🗺️ Best Route Finder (Google Maps)",
    "📌 Current Location Finder",
    "🛍️ Find Nearby Shops",
    "🚘 Quick Route to Destination",
    "📧 Send Photo via Email",
    "🎥 Send Video via Email",
    "📷 Webcam Photo Capture",



])

# --- Tool 1: Show My Location on Google Maps ---
if tool == "📍 Show My Location on Google Maps":
    st.markdown("### 📍 Show My Location on Google Maps")
    location_html = """
    <html><body>
    <h2>Click below to show your location on Google Maps</h2>
    <button onclick="showMyLocation()">Show My Location</button>
    <script>
        function showMyLocation() {
          if (navigator.geolocation) {
            navigator.geolocation.getCurrentPosition(function (position) {
              const latitude = position.coords.latitude;
              const longitude = position.coords.longitude;
              const googleMapsUrl = `https://www.google.com/maps?q=${latitude},${longitude}`;
              window.open(googleMapsUrl, '_blank');
            }, function (error) {
              alert("Unable to retrieve location. Error: " + error.message);
            });
          } else {
            alert("Geolocation is not supported by your browser.");
          }
        }
    </script></body></html>
    """
    st.components.v1.html(location_html, height=300, scrolling=False)

# --- Tool 2: Twilio SMS Sender ---
elif tool == "📩 Twilio SMS Sender":
    st.markdown("### 📩 Twilio SMS Sender")
    phone = st.text_input("📱 Phone number", placeholder="+91...")
    message = st.text_area("💬 Message")
    if st.button("📤 Send SMS"):
        if not phone or not message:
            st.warning("Please enter both number and message.")
        else:
            try:
                res = requests.post("http://localhost:3000/send-sms", json={"to": phone, "message": message})
                if res.status_code == 200:
                    st.success("✅ SMS sent successfully!")
                else:
                    st.error(f"❌ Error: {res.text}")
            except Exception as e:
                st.error(f"❌ Failed to connect: {e}")

# --- Tool 3: WhatsApp Web Messenger ---
elif tool == "💬 WhatsApp Web Messenger":
    st.markdown("### 💬 Send WhatsApp Message via Web")
    whatsapp_html = """
    <html><body>
      <label>Phone Number (with country code):</label><br>
      <input type="text" id="number" placeholder="e.g. 919876543210"><br><br>
      <label>Message:</label><br>
      <input type="text" id="message" placeholder="Type your message"><br><br>
      <button onclick="sendMessage()">Send on WhatsApp</button>

      <script>
        function sendMessage() {
          const number = document.getElementById("number").value;
          const message = document.getElementById("message").value;
          if (!number || !message) {
            alert("Please enter both phone number and message.");
            return;
          }
          const url = `https://wa.me/${number}?text=${encodeURIComponent(message)}`;
          window.open(url, '_blank');
        }
      </script>
    </body></html>
    """
    st.components.v1.html(whatsapp_html, height=400, scrolling=False)

# --- Tool 5: Best Route Finder (Google Maps) ---
elif tool == "🗺️ Best Route Finder (Google Maps)":
    st.markdown("### 🗺️ Best Route Finder on Google Maps")
    route_html = """
    <html><body>
      <input type="text" id="start" placeholder="Enter Start Location (optional)"><br>
      <input type="text" id="end" placeholder="Enter Destination" required><br><br>
      <button onclick="showRoute()">Show Route</button>
      <script>
        function showRoute() {
          const start = document.getElementById("start").value;
          const end = document.getElementById("end").value;

          if (!end) {
            alert("Please enter a destination.");
            return;
          }

          if (start) {
            const routeUrl = `https://www.google.com/maps/dir/?api=1&origin=${encodeURIComponent(start)}&destination=${encodeURIComponent(end)}&travelmode=driving`;
            window.open(routeUrl, '_blank');
          } else {
            if (navigator.geolocation) {
              navigator.geolocation.getCurrentPosition(
                function(position) {
                  const lat = position.coords.latitude;
                  const lng = position.coords.longitude;
                  const routeUrl = `https://www.google.com/maps/dir/?api=1&origin=${lat},${lng}&destination=${encodeURIComponent(end)}&travelmode=driving`;
                  window.open(routeUrl, '_blank');
                },
                function(error) {
                  alert("Error getting current location: " + error.message);
                }
              );
            } else {
              alert("Geolocation is not supported by this browser.");
            }
          }
        }
      </script>
    </body></html>
    """
    st.components.v1.html(route_html, height=400, scrolling=False)

# --- Tool 6: Current Location Finder ---
elif tool == "📌 Current Location Finder":
    st.markdown("### 📌 Find My Current Location")
    location_finder_html = """
    <html><body>
      <h3>Click the button to get your location</h3>
      <button onclick="getLocation()">Get Location</button>
      <div id="location" style="margin-top: 20px; font-size: 1.2rem;"></div>

      <script>
        function getLocation() {
          const locationDiv = document.getElementById("location");

          if (navigator.geolocation) {
            navigator.geolocation.getCurrentPosition(
              function(position) {
                const latitude = position.coords.latitude;
                const longitude = position.coords.longitude;
                locationDiv.innerHTML = `Latitude: ${latitude}<br>Longitude: ${longitude}`;
              },
              function(error) {
                locationDiv.innerHTML = `Error: ${error.message}`;
              }
            );
          } else {
            locationDiv.innerHTML = "Geolocation is not supported by this browser.";
          }
        }
      </script>
    </body></html>
    """
    st.components.v1.html(location_finder_html, height=400, scrolling=False)

# --- Tool 7: Find Nearby Shops ---
elif tool == "🛍️ Find Nearby Shops":
    st.markdown("### 🛍️ Find Nearby Shops using Google Maps")
    shop_finder_html = """
    <html><body>
      <h3>Find Nearby Shops</h3>
      <button onclick="findShops()">Show Nearby Shops</button>

      <script>
        function findShops() {
          if (navigator.geolocation) {
            navigator.geolocation.getCurrentPosition(
              function(position) {
                const lat = position.coords.latitude;
                const lng = position.coords.longitude;
                const mapsUrl = `https://www.google.com/maps/search/shops/@${lat},${lng},15z`;
                window.open(mapsUrl, '_blank');
              },
              function(error) {
                alert("Error getting location: " + error.message);
              }
            );
          } else {
            alert("Geolocation is not supported by your browser.");
          }
        }
      </script>
    </body></html>
    """
    st.components.v1.html(shop_finder_html, height=400, scrolling=False)

    # --- Tool 8: Quick Route to Destination ---
elif tool == "🚘 Quick Route to Destination":
    st.markdown("### 🚘 Quick Route from Your Location to Destination")

    quick_route_html = """
    <html>
    <head>
      <style>
        body {
          font-family: Arial;
          max-width: 400px;
          margin: 50px auto;
          text-align: center;
        }
        input, button {
          width: 100%;
          padding: 12px;
          margin: 10px 0;
          font-size: 16px;
        }
      </style>
    </head>
    <body>
      <h2>Show Route in Google Maps</h2>
      <input type="text" id="destination" placeholder="Enter destination (e.g. Taj Mahal)" />
      <button onclick="showRoute()">Show Route</button>

      <script>
        function showRoute() {
          const destination = document.getElementById("destination").value;
          if (!destination) {
            alert("Please enter a destination.");
            return;
          }

          if (!navigator.geolocation) {
            alert("Geolocation is not supported by your browser.");
            return;
          }

          navigator.geolocation.getCurrentPosition(position => {
            const lat = position.coords.latitude;
            const lng = position.coords.longitude;

            const mapsUrl = `https://www.google.com/maps/dir/?api=1&origin=${lat},${lng}&destination=${encodeURIComponent(destination)}&travelmode=driving`;
            window.open(mapsUrl, '_blank');
          }, () => {
            alert("Could not get your current location.");
          });
        }
      </script>
    </body>
    </html>
    """
    st.components.v1.html(quick_route_html, height=400, scrolling=False)

# --- Tool 9: Send Email with Photo Attachment ---
elif tool == "📧 Send Photo via Email":
    st.markdown("### 📧 Send Photo via Email")

    to = st.text_input("✉️ Recipient Email", placeholder="e.g. someone@example.com")
    subject = st.text_input("📝 Subject")
    message = st.text_area("💬 Message")
    image = st.file_uploader("📷 Upload Photo", type=["png", "jpg", "jpeg"])

    if st.button("📤 Send Email"):
        if not to or not subject or not message:
            st.warning("Please fill in all fields.")
        elif not image:
            st.warning("Please upload an image.")
        else:
            try:
                # Save uploaded file temporarily
                with open("temp_upload.jpg", "wb") as f:
                    f.write(image.read())

                with open("temp_upload.jpg", "rb") as file_data:
                    files = {
                        "image": ("photo.jpg", file_data, "image/jpeg")
                    }
                    data = {
                        "to": to,
                        "subject": subject,
                        "message": message
                    }

                    res = requests.post("http://localhost:3000/send-email", files=files, data=data)

                if res.status_code == 200:
                    st.success("✅ Email sent successfully!")
                else:
                    st.error(f"❌ Error: {res.text}")

            except Exception as e:
                st.error(f"❌ Failed to send: {e}")
            finally:
                if os.path.exists("temp_upload.jpg"):
                    os.remove("temp_upload.jpg")

# --- Tool 10: Send Video via Email ---
elif tool == "🎥 Send Video via Email":
    st.markdown("### 🎥 Send Video via Email")

    to = st.text_input("✉️ Recipient Email", placeholder="e.g. someone@example.com")
    subject = st.text_input("📝 Subject")
    message = st.text_area("💬 Message")
    video = st.file_uploader("🎬 Upload Video", type=["mp4", "mov", "avi"])

    if st.button("📤 Send Video Email"):
        if not to or not subject or not message:
            st.warning("Please fill in all fields.")
        elif not video:
            st.warning("Please upload a video.")
        else:
            try:
                # Save uploaded video temporarily
                temp_path = "temp_upload.mp4"
                with open(temp_path, "wb") as f:
                    f.write(video.read())

                with open(temp_path, "rb") as f:
                    files = {
                        "video": (video.name, f, "video/mp4")
                    }
                    data = {
                        "to": to,
                        "subject": subject,
                        "message": message
                    }
                    res = requests.post("http://localhost:3000/send-email", files=files, data=data)

                if res.status_code == 200:
                    st.success("✅ Video email sent successfully!")
                else:
                    st.error(f"❌ Error: {res.text}")
            except Exception as e:
                st.error(f"❌ Failed to send: {e}")
            finally:
                if os.path.exists(temp_path):
                    os.remove(temp_path)

# --- Tool: Webcam Photo Capture ---
elif tool == "📷 Webcam Photo Capture":
    st.markdown("### 📷 Capture Photo with Webcam")

    capture_html = """
    <html>
    <head>
      <style>
        video, canvas {
          display: block;
          margin: 10px auto;
          border: 2px solid #333;
        }
        button {
          display: block;
          margin: 20px auto;
          padding: 10px 20px;
          font-size: 18px;
        }
      </style>
    </head>
    <body>
      <video id="video" width="400" height="300" autoplay></video>
      <canvas id="canvas" width="400" height="300" style="display: none;"></canvas>
      <button id="capture">Capture & Download Photo</button>

      <script>
        const video = document.getElementById('video');
        const canvas = document.getElementById('canvas');
        const button = document.getElementById('capture');

        navigator.mediaDevices.getUserMedia({ video: true })
          .then((stream) => {
            video.srcObject = stream;
          })
          .catch((err) => {
            alert('Error accessing webcam: ' + err);
          });

        button.addEventListener('click', () => {
          const context = canvas.getContext('2d');
          context.drawImage(video, 0, 0, canvas.width, canvas.height);

          const imageURL = canvas.toDataURL('image/png');

          const link = document.createElement('a');
          link.href = imageURL;
          link.download = 'photo.png';
          document.body.appendChild(link);
          link.click();
          document.body.removeChild(link);
        });
      </script>
    </body>
    </html>
    """

    st.components.v1.html(capture_html, height=500, scrolling=False)


                

