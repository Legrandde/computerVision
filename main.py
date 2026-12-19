from unittest import result

import cv2
import numpy as np
import matplotlib.pyplot as plt

img = cv2.imread("./images/img.png")
if img is None:
    raise FileNotFoundError("Cannot read the image")
roi = img[50:, 200:]
copy = roi.copy()
hsv = cv2.cvtColor(copy, cv2.COLOR_BGR2HSV)
lower = np.array([0, 100, 80])
upper = np.array([10, 255, 255])
mask = cv2.inRange(hsv, lower, upper)
result = cv2.bitwise_and(roi, roi, mask=mask)
cv2.imshow("resultat", result)
cv2.waitKey(0)
cv2.destroyAllWindows()