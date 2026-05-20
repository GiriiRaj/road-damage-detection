import cv2
import os

def extract_frames(cap, output_folder="outputs/frames", step=10):
    
    os.makedirs(output_folder, exist_ok=True)

    frame_id = 0
    saved_frames = []

    while True:
        ret, frame = cap.read()
        if not ret:
            break

        if frame_id % step == 0:
            path = f"{output_folder}/frame_{frame_id}.jpg"
            cv2.imwrite(path, frame)
            saved_frames.append(path)

        frame_id += 1

    cap.release()
    return saved_frames