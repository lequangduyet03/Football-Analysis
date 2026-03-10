import cv2

def read_video(video_path):
    cap = cv2.VideoCapture(video_path)

    if not cap.isOpened():
        raise ValueError(f" Cannot open video: {video_path}")

    frames = []
    while True:
        ret, frame = cap.read()
        if not ret:
            break
        frames.append(frame)

    cap.release()
    print(f" Read {len(frames)} frames")

    return frames

def save_video(ouput_video_frames, output_video_path):
    if len(ouput_video_frames) == 0:
        raise ValueError(" No frames to save")

    fourcc = cv2.VideoWriter_fourcc(*'XVID')
    h, w = ouput_video_frames[0].shape[:2]

    out = cv2.VideoWriter(output_video_path, fourcc, 24, (w, h))

    for frame in ouput_video_frames:
        out.write(frame)

    out.release()