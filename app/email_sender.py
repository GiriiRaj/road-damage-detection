import smtplib
from email.message import EmailMessage
import os


def send_email_report(receiver_email):

    # 🔐 Your credentials
    sender_email = "roadinspectioncrew@gmail.com"
    sender_password = "lqqr qwdu zist gjwa"   # Use Gmail App Password

    subject = "Road Inspection Report"
    body = "Attached are the latest pothole detection reports."

    msg = EmailMessage()
    msg['Subject'] = subject
    msg['From'] = sender_email
    msg['To'] = receiver_email
    msg.set_content(body)

    # 📁 Folder paths
    report_folder = "outputs/reports"
    video_path = "outputs/annotated/output_video.mp4"

    attachments = []

    # 📄 Add all report files dynamically
    if os.path.exists(report_folder):
        for file in os.listdir(report_folder):
            file_path = os.path.join(report_folder, file)
            attachments.append(file_path)

    # 🎥 Add video if exists
    if os.path.exists(video_path):
        attachments.append(video_path)

    print("📎 Attachments:", attachments)

    # 📤 Attach files to email
    for file_path in attachments:
        try:
            with open(file_path, 'rb') as f:
                file_data = f.read()
                file_name = os.path.basename(file_path)

            msg.add_attachment(
                file_data,
                maintype='application',
                subtype='octet-stream',
                filename=file_name
            )
        except Exception as e:
            print(f"⚠️ Skipping {file_path}: {e}")

    # 📧 Send email
    try:
        with smtplib.SMTP_SSL('smtp.gmail.com', 465) as smtp:
            smtp.login(sender_email, sender_password)
            smtp.send_message(msg)

        print("✅ Email sent successfully!")

    except Exception as e:
        print(f"❌ Email failed: {e}")