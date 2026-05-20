import streamlit as st
import os
import sys

# ✅ FIX IMPORT PATH
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from app.email_sender import send_email_report

st.set_page_config(page_title="Road Damage Detection", layout="wide")

st.title("🚧 Road Damage Detection Dashboard")

st.write("Upload a road inspection video to detect potholes and generate reports.")

# ---------------- SESSION STATE ---------------- #
if "processed" not in st.session_state:
    st.session_state.processed = False

# ---------------- FILE UPLOAD ---------------- #
uploaded_video = st.file_uploader("Upload Video", type=["mp4"])

if uploaded_video:

    video_path = "road_video.mp4"

    # Save uploaded video
    with open(video_path, "wb") as f:
        f.write(uploaded_video.read())

    st.success("✅ Video uploaded successfully!")

    # ---------------- RUN BUTTON ---------------- #
    if st.button("🚀 Run Detection"):

        st.session_state.processed = True

        st.write("⚙️ Running detection pipeline...")
        os.system("python main.py")

        st.success("✅ Processing complete!")

# ---------------- SHOW OUTPUTS ---------------- #
if st.session_state.processed:

    # ✅ CLEAN RESULT STATUS (REPLACES VIDEO PLAYER)
    st.subheader("📊 Detection Summary")
    st.success("Pothole detection completed successfully!")

    st.info("👉 Processed results are available as reports and annotated frames.")

    # 📄 REPORT DOWNLOADS
    st.subheader("📄 Download Reports")

    report_folder = "outputs/reports"

    for file in ["report.csv", "report.json", "report.pdf"]:
        path = os.path.join(report_folder, file)

        if os.path.exists(path):
            with open(path, "rb") as f:
                st.download_button(
                    label=f"Download {file}",
                    data=f,
                    file_name=file,
                    mime="application/octet-stream"
                )
        else:
            st.warning(f"{file} not found.")

    # ---------------- EMAIL SECTION ---------------- #
    st.subheader("📧 Send Report to Authority")

    email = st.text_input("Enter Department Email")

    if st.button("📤 Send Email Report"):

        if email:
            try:
                send_email_report(email)
                st.success("✅ Email sent successfully!")
            except Exception as e:
                st.error(f"❌ Failed to send email: {e}")
        else:
            st.warning("⚠️ Please enter an email address")

    st.info("👉 Go to 'Annotated Frames' page from sidebar to view all frame results")