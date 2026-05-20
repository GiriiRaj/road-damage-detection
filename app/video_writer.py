import cv2
import os

def create_video_from_frames(frame_folder, output_path, fps=20):
    frames = sorted(os.listdir(frame_folder))

    if not frames:
        print("No frames found!")
        return

    # Read first frame to get size
    first_frame = cv2.imread(os.path.join(frame_folder, frames[0]))
    height, width, _ = first_frame.shape

    fourcc = cv2.VideoWriter_fourcc(*'mp4v')    
    video = cv2.VideoWriter(output_path, fourcc, fps, (width, height))

    for frame_name in frames:
        frame_path = os.path.join(frame_folder, frame_name)
        frame = cv2.imread(frame_path)

        if frame is None:
            continue

        video.write(frame)

    video.release()
    print(f"Video saved at: {output_path}")