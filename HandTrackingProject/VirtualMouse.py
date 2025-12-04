# This script uses the autopy library to automate computer actions
# (mouse, keyboard, screen capture). Supports Windows and Ubuntu.


import cv2
import numpy as np
import HandTrackingModule as htm
import time
import autopy


###############################
wCam, hCam = 640,480
frameR = 50 # Rrame reduction
smoothening = 10
###############################
cap = cv2.VideoCapture(0)
cap.set(3,wCam)
cap.set(4,hCam)
pTime= 0
plocX, plocY =0, 0
clocX, clocY = 0, 0
wScr, hScr = autopy.screen.size()
#print( wScr, hScr)

detector = htm.handDetector(maxHands=1)
while True:
    #Find hand Landmarks
    success , img = cap.read()
    img = detector.findHands(img)
    lmList = detector.findPosition(img)
    bbox   = detector.findBox(img)
    # Get the tip of index and middle fingers
    if len(lmList) != 0:
        x1,y1 = lmList[8][1:]
        x2, y2 = lmList[12][1:]
        #Check whitch finger are up
        fingers = detector.fingerUp()
        #print(fingers)
        cv2.rectangle(img, (frameR, frameR), (wCam - frameR, hCam - frameR), (255, 0, 255), 2)
        # Moving Mode :Only Index finger
        if fingers[1] == 1 and fingers[2]==0:
            #Convert Coordinates

            x3 = np.interp(x1, (frameR,wCam-frameR),(0,wScr))
            y3 = np.interp(y1, (frameR, wCam-frameR), (0, wScr))
            #Smoothen Values
            clocX = plocX + (x3 - plocX)/smoothening
            clocY = plocY + (y3 - plocY) / smoothening

            #Move mouse
            autopy.mouse.move(wScr-clocX, clocY)
            cv2.circle(img,(x1,y1), 10,(255,0,255),cv2.FILLED)
            plocX, plocY = clocX, clocY
        #Clicking Mode : Both index and middle fingers are up
        if fingers[1] == 1 and fingers[2] == 1:
            # Find distance between fingers
            lenght , img, lineInfo = detector.fingerDistance(8,12,img)
            #print(lenght)
            # Click mouse if distance short
            if lenght < 40:
                cv2.circle(img, (lineInfo[4], lineInfo[5]), 10, (0, 255, 0), cv2.FILLED)
                autopy.mouse.click()



    #Frame rate
    cTime = time.time()
    fps = 1/ (cTime-pTime)
    pTime = cTime
    cv2.putText(img, f'FPS: {int(fps)}', (20, 50), cv2.FONT_HERSHEY_PLAIN, 3, (255, 0, 0), 3)
    #Display
    cv2.imshow("Image", img)
    cv2.waitKey(1)