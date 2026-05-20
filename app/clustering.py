from sklearn.cluster import DBSCAN
import numpy as np

def cluster_potholes(detections):

    if len(detections) == 0:
        return detections

    centers = []

    for d in detections:
        x1, y1, x2, y2 = d["bbox"]
        cx = (x1 + x2) / 2
        cy = (y1 + y2) / 2
        centers.append([cx, cy])

    centers = np.array(centers)

    clustering = DBSCAN(eps=50, min_samples=1).fit(centers)
    labels = clustering.labels_

    for i, d in enumerate(detections):
        d["cluster_id"] = int(labels[i])

    return detections