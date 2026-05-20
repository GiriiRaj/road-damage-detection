from app.video_loader import load_video
from app.frame_extractor import extract_frames
from app.detector import detect_potholes
from app.severity import calculate_severity
from app.clustering import cluster_potholes
from app.priority import calculate_priority   
from app.annotator import annotate
from app.video_writer import create_video_from_frames
from app.report_generator import generate_reports
from app.email_sender import send_email_report


import cv2
import os

# Load video
video = load_video("road_video.mp4")

# Extract frames
frames = extract_frames(video)

# Output directories
annotated_dir = "outputs/annotated"
os.makedirs(annotated_dir, exist_ok=True)

# 🧠 Report data storage
report_data = []

# Process each frame
for i, frame_path in enumerate(frames):

    frame = cv2.imread(frame_path)

    if frame is None:
        print(f"Skipping frame {frame_path}")
        continue

    # Detect potholes
    detections = detect_potholes(frame)

    # Add severity
    for d in detections:
        severity, area = calculate_severity(d["bbox"], frame.shape)
        d["severity"] = severity
        d["area"] = area

    # Cluster
    clustered_detections = cluster_potholes(detections)

    # 🔥 ADD PRIORITY SCORING
    clustered_detections = calculate_priority(clustered_detections)

    # Collect report data (UPDATED)
    for d in clustered_detections:
        report_data.append({
            "frame": i,
            "bbox": d["bbox"],
            "area": d["area"],
            "severity": d["severity"],
            "cluster": d.get("cluster_id", -1),
            "priority_score": d["priority_score"],     # ✅ NEW
            "priority_label": d["priority_label"]      # ✅ NEW
        })

    # Annotate
    annotated_frame = annotate(frame, clustered_detections)

    # Save frame
    output_path = f"{annotated_dir}/frame_{i:04d}.jpg"
    cv2.imwrite(output_path, annotated_frame)

# Create video
create_video_from_frames(
    frame_folder=annotated_dir,
    output_path="outputs/final_output.mp4",
    fps=20
)

# Generate reports
generate_reports(report_data)

print("✅ Pipeline complete with PRIORITY SCORING 🚀")

# 📧 Send report to department
send_email_report("roaddept@gmail.com")