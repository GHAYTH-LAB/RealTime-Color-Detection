import os
import cv2
from util import get_limits
from PIL import Image
yellow_to_detect=(0,255,255)
webcam=cv2.VideoCapture(0)
while True:
    ret,frame=webcam.read()
    hsv_image=cv2.cvtColor(frame,cv2.COLOR_BGR2HSV)
    lower_limit,upper_limit=get_limits(color=yellow_to_detect)
    mask=cv2.inRange(hsv_image,lower_limit,upper_limit)
    mask_pil=Image.fromarray(mask)
    bbox=mask_pil.getbbox()
    if bbox is not None:
        x1,y1,x2,y2=bbox
        frame=cv2.rectangle(frame,(x1,y1),(x2,y2),(0,255,0),5)
    cv2.imshow("RealTime-Color-Detection",frame)
    if(cv2.waitKey(50) & 0XFF==ord("q")):
        break
webcam.release()
cv2.destroyAllWindows()
