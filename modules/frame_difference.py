
import cv2
import numpy as np


def calculate_frame_difference(frame1, frame2, threshold=25):

    # 1. Calculate absolute difference
    difference = cv2.absdiff(frame1, frame2)

    # 2. Convert difference to grayscale
    gray_difference = cv2.cvtColor(
        difference,
        cv2.COLOR_BGR2GRAY
    )

    # 3. Apply threshold
    _, binary_mask = cv2.threshold(
        gray_difference,
        threshold,
        255,
        cv2.THRESH_BINARY
    )

    # 4. Calculate changed pixels
    total_pixels = binary_mask.size

    changed_pixels = cv2.countNonZero(binary_mask)

    changed_percentage = (
        changed_pixels / total_pixels
    ) * 100

    # 5. Calculate average difference
    average_difference = np.mean(gray_difference)

    return {
        "difference": difference,
        "gray_difference": gray_difference,
        "binary_mask": binary_mask,
        "changed_pixels": changed_pixels,
        "changed_percentage": changed_percentage,
        "average_difference": average_difference
    }
