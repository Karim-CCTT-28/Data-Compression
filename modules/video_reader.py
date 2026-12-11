
import cv2


def get_video_info(video_path):

    cap = cv2.VideoCapture(video_path)

    if not cap.isOpened():
        raise ValueError("Cannot open video file.")

    try:
        fps = cap.get(cv2.CAP_PROP_FPS)
        frame_count = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
        width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
        height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))

        duration = frame_count / fps if fps > 0 else 0

        return {
            "fps": fps,
            "frame_count": frame_count,
            "width": width,
            "height": height,
            "duration": duration
        }

    finally:
        cap.release()


def read_frames(video_path, max_frames=None):

    cap = cv2.VideoCapture(video_path)

    if not cap.isOpened():
        raise ValueError("Cannot open video file.")

    count = 0

    try:
        while True:

            if max_frames is not None and count >= max_frames:
                break

            ret, frame = cap.read()

            if not ret:
                break

            yield count, frame

            count += 1

    finally:
        cap.release()


def read_frame_pair(video_path, frame_index):

    cap = cv2.VideoCapture(video_path)

    if not cap.isOpened():
        raise ValueError("Cannot open video file.")

    try:
        cap.set(cv2.CAP_PROP_POS_FRAMES, frame_index)

        ret1, frame1 = cap.read()
        ret2, frame2 = cap.read()

        if not ret1 or not ret2:
            raise ValueError("Cannot read selected frames.")

        return frame1, frame2

    finally:
        cap.release()
