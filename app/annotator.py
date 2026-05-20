import cv2
import os

def annotate(image, detections, output_path=None):

    # Title (top-left)
    cv2.putText(
        image,
        "ACAPD-Net Pothole Detection",
        (20, 40),
        cv2.FONT_HERSHEY_SIMPLEX,
        1,
        (255, 255, 0),
        2
    )

    # If NO detections
    if len(detections) == 0:
        cv2.putText(
            image,
            "No Potholes Detected",
            (50, 100),
            cv2.FONT_HERSHEY_SIMPLEX,
            1,
            (0, 0, 255),
            2
        )

    # Draw detections
    for d in detections:

        x1, y1, x2, y2 = map(int, d["bbox"])
        severity = d.get("severity", "N/A")
        cluster = d.get("cluster_id", -1)

        # 🎨 Color based on severity
        if severity == "LOW":
            color = (0, 255, 0)       # Green
        elif severity == "MEDIUM":
            color = (0, 165, 255)     # Orange
        else:
            color = (0, 0, 255)       # Red

        label = f"{severity} | C{cluster}"

        # Draw bounding box
        cv2.rectangle(image, (x1, y1), (x2, y2), color, 2)

        # Draw filled label box
        cv2.rectangle(image, (x1, y1-30), (x1 + 160, y1), color, -1)

        # Put label text
        cv2.putText(
            image,
            label,
            (x1 + 5, y1 - 8),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.6,
            (255, 255, 255),
            2
        )

    # Save frame if path provided
    if output_path is not None:
        os.makedirs(os.path.dirname(output_path), exist_ok=True)
        cv2.imwrite(output_path, image)

    return image