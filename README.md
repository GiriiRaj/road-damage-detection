# 🚧 ACAPD-Net: AI-Based Context-Aware Pothole Detection and Severity Analysis

An intelligent road damage detection system that uses deep learning and computer vision techniques to automatically detect potholes from road inspection videos, analyze severity, generate structured reports, and visualize results through an interactive dashboard.

---

## 📌 Project Overview

Road damage detection is essential for maintaining safe transportation infrastructure. Manual inspection methods are time-consuming, expensive, and prone to human error.  

This project introduces **ACAPD-Net**, an automated road damage detection framework that combines:

- 🎥 Video-based road inspection
- 🧠 YOLOv8-based pothole detection
- 📊 Adaptive severity analysis
- 📍 Spatial clustering
- 📄 Automated report generation
- 📧 Email notification system
- 📈 Streamlit dashboard visualization

The system processes road inspection videos frame-by-frame and generates actionable maintenance insights for authorities.

---

# 🏗️ System Architecture

```text
ROAD INSPECTION VIDEO
        │
        ▼
   VIDEO UPLOAD
        │
        ▼
 FRAME EXTRACTION
      (OpenCV)
        │
        ▼
   PREPROCESSING
Resize | Normalize | Noise Reduction
        │
        ▼
 POTHOLE DETECTION
    (YOLOv8n)
        │
        ▼
 CONTEXT-AWARE FILTERING
Remove False Positives
        │
        ▼
 ADAPTIVE SEVERITY SCORING
Area | Texture | Edge Analysis
        │
        ▼
   OUTPUT GENERATION
 ├ Annotated Frames
 ├ JSON Damage Report
 └ CSV Maintenance Report
        │
        ▼
 VISUALIZATION DASHBOARD
     (Streamlit)
```

---

# ✨ Features

- 🚘 Real-time road damage detection from videos
- 🕳️ Accurate pothole localization using YOLOv8
- 📏 Severity estimation based on damage characteristics
- 📄 Automatic CSV and JSON report generation
- 📧 Email notification support
- 📊 Interactive Streamlit dashboard
- 🖼️ Annotated output frames and videos
- ⚡ Lightweight and scalable architecture

---

# 🧩 Modules

## 1️⃣ Input Module
Handles uploading and loading road inspection videos into the system.

### Functions
- Video acquisition
- Input validation
- File handling

---

## 2️⃣ Frame Extraction Module
Extracts individual frames from uploaded videos using OpenCV.

### Functions
- Frame sampling
- Frame sequencing
- Video-to-image conversion

---

## 3️⃣ Preprocessing Module
Enhances image quality before detection.

### Functions
- Image resizing
- Noise reduction
- Normalization
- Contrast enhancement

---

## 4️⃣ Pothole Detection Module
Detects potholes using the YOLOv8 deep learning model.

### Functions
- Object detection
- Bounding box generation
- Confidence score prediction

---

## 5️⃣ Severity Analysis Module
Analyzes pothole severity based on geometric and texture features.

### Parameters
- Area
- Edge density
- Surface texture
- Damage spread

---

## 6️⃣ Report Generation Module
Creates structured maintenance reports.

### Outputs
- JSON reports
- CSV reports
- Detection summaries

---

## 7️⃣ Email Notification Module
Automatically sends generated reports to authorities or users.

### Features
- SMTP integration
- Automated alerts
- Report attachment support

---

## 8️⃣ Dashboard Module
Interactive visualization dashboard developed using Streamlit.

### Features
- Detection preview
- Statistics visualization
- Report download
- Video processing interface

---

# 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core Programming |
| YOLOv8 | Object Detection |
| OpenCV | Image & Video Processing |
| Streamlit | Dashboard UI |
| NumPy | Numerical Operations |
| Pandas | Report Handling |
| Matplotlib | Visualization |
| SMTP | Email Notifications |

---

# 📂 Project Structure

```text
road_damage_detection/
│
├── app/
│   ├── detector.py
│   ├── frame_extractor.py
│   ├── report_generator.py
│   ├── severity.py
│   └── email_sender.py
│
├── dashboard/
│   └── app.py
│
├── outputs/
├── reports/
├── models/
├── requirements.txt
├── README.md
└── .gitignore
```

---

# ⚙️ Installation

## Clone Repository

```bash
git clone https://github.com/yourusername/road-damage-detection.git
```

## Navigate to Project Folder

```bash
cd road-damage-detection
```

## Install Dependencies

```bash
pip install -r requirements.txt
```

---

# ▶️ How to Run

## Run Dashboard

```bash
streamlit run dashboard/app.py
```

---

# 📊 Output

The system generates:

- ✅ Annotated pothole images
- ✅ Processed videos
- ✅ CSV maintenance reports
- ✅ JSON damage reports
- ✅ Severity analysis results

---

# 🎯 Applications

- Smart city infrastructure monitoring
- Highway maintenance systems
- Municipal road inspection
- Automated pavement analysis
- Transportation safety systems

---

# 🔮 Future Enhancements

- 🌍 GPS-based pothole mapping
- ☁️ Cloud deployment
- 📱 Mobile application integration
- 🚗 Real-time vehicle-mounted detection
- 🧠 Multi-damage classification
- 📌 Geo-tagged maintenance tracking

---

# 👨‍💻 Author

**Giriraj KK**  
AI & Computer Vision Enthusiast

---

# 📜 License

This project is developed for academic and research purposes.
