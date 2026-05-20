def calculate_severity(bbox, frame_shape):

    x1, y1, x2, y2 = map(int, bbox)

    width = x2 - x1
    height = y2 - y1

    area = width * height
    frame_area = frame_shape[0] * frame_shape[1]

    normalized_area = area / frame_area

    if normalized_area < 0.01:
        severity = "LOW"
    elif normalized_area < 0.05:
        severity = "MEDIUM"
    else:
        severity = "HIGH"

    return severity, area