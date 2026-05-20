def calculate_priority(detections):

    # Count potholes per cluster
    cluster_counts = {}

    for d in detections:
        cluster_id = d.get("cluster_id", -1)
        cluster_counts[cluster_id] = cluster_counts.get(cluster_id, 0) + 1

    for d in detections:

        # ---------- Severity Score ----------
        severity = d["severity"]

        if severity == "LOW":
            severity_score = 10
        elif severity == "MEDIUM":
            severity_score = 30
        else:
            severity_score = 60

        # ---------- Area Score ----------
        area = d["area"]
        area_score = min(area / 5000, 1) * 20  # normalize

        # ---------- Cluster Score ----------
        cluster_size = cluster_counts.get(d.get("cluster_id", -1), 1)
        cluster_score = min(cluster_size / 5, 1) * 20

        # ---------- Final Score ----------
        priority_score = severity_score + area_score + cluster_score

        # Cap at 100
        priority_score = min(priority_score, 100)

        # Assign label
        if priority_score > 70:
            priority_label = "HIGH"
        elif priority_score > 40:
            priority_label = "MEDIUM"
        else:
            priority_label = "LOW"

        d["priority_score"] = round(priority_score, 2)
        d["priority_label"] = priority_label

    return detections