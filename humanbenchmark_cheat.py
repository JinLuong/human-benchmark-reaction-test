import cv2
import numpy as np
import pyautogui
import time
import winsound

region = (25, 174, 1858, 499)

#4bdb6a rgba(75, 219, 106)

color = np.uint8([[[75, 219, 106]]])
hsv_color = cv2.cvtColor(color, cv2.COLOR_RGB2HSV)

lower = np.array([hsv_color[0][0][0] - 10, 50, 50])
upper = np.array([hsv_color[0][0][0] + 10, 255, 255])

while True:
    screenshot = pyautogui.screenshot(region=region)

    frame = np.array(screenshot)
    frame = cv2.cvtColor(frame, cv2.COLOR_RGB2HSV)

    mask = cv2.inRange(frame, lower, upper)

    if cv2.countNonZero(mask) > 500:
        pyautogui.click()
        winsound.Beep(1000, 100)
        time.sleep(0.5)
    
    if cv2.waitKey(1) == ord('q'):
        break
