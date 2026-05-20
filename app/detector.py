import cv2

def detect_potholes(image):

    detections = []

    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    blur = cv2.GaussianBlur(gray, (7, 7), 0)

    thresh = cv2.adaptiveThreshold(
        blur, 255,
        cv2.ADAPTIVE_THRESH_GAUSSIAN_C,
        cv2.THRESH_BINARY_INV,
        11, 2
    )

    contours, _ = cv2.findContours(
        thresh, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE
    )

    for cnt in contours:

        area = cv2.contourArea(cnt)

        if 1000 < area < 50000:

            x, y, w, h = cv2.boundingRect(cnt)
            aspect_ratio = w / float(h)

            if 0.5 < aspect_ratio < 2.5:

                detections.append({
                    "bbox": [x, y, x + w, y + h],
                    "confidence": 0.6
                })

    return detections