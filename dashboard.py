import cv2
import numpy as np

def show_dashboard(state):
    canvas = np.zeros((400, 600, 3), dtype=np.uint8)

    y = 40
    for key, value in state.items():
        cv2.putText(
            canvas,
            f"{key}: {value}",
            (20, y),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.7,
            (0, 255, 0),
            2
        )
        y += 40

    cv2.imshow("ALFRED :: SYSTEM DASHBOARD", canvas)
    cv2.waitKey(1)