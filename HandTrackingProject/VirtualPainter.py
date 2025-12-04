import cv2
import numpy as np
import time
import HandTrackingModule as htm
import os


#################
bruchThickness = 15
eraserThickness = 50
#################


folderPath = "Header"
myList = os.listdir(folderPath)
myList = sorted(myList)
print(myList)
overlayList = []
drawColor = (255,255,255)
canvaColor = (255,255,255)
wCam, hCam = 1280, 720

for imPath in myList:
    image = cv2.imread(f'{folderPath}/{imPath}')
    overlayList.append(image)
print(len(overlayList))
header = overlayList[0]

cap = cv2.VideoCapture(0)
cap.set(3, wCam)
cap.set(4, hCam)

detector =htm.handDetector(detectionCon=0.85)
xp , yp = 0 , 0

imgCanvas = np.zeros((hCam, wCam,3),np.uint8)
imgCanvas[:] = canvaColor
while True:

    # Import image
    sucess, img = cap.read()
    img = cv2.flip(img,1)
    #Find Hand Landmarks
    img = detector.findHands(img)
    lmList= detector.findPosition(img, draw=False)
    if len(lmList) != 0:
       # print(lmList)
        #tip of index and middle fingers
        x1,y1 = lmList[8][1:]
        x2, y2 = lmList[12][1:]

        #Check which fingers are up
        fingers = detector.fingerUp(True)
        #print(fingers)
        #Selection mode - Two finger are up
        if fingers[1] and fingers[2]:
            xp, yp = 0, 0
            print("selection mode ")
            #chechking of click
            if y1 < 125:
                if  x1 <500 :
                    header = overlayList[0]
                elif 550 < x1 < 650:
                    header = overlayList[1]
                    drawColor=(255, 192, 203)
                elif 700 < x1 < 750:
                    header=overlayList[2]
                    drawColor=(255, 0, 0)
                elif 900 < x1 < 1050:
                     header=overlayList[3]
                     drawColor=(0, 255, 0)
                elif 1100 < x1 < 1150:
                    header=overlayList[4]
                    drawColor=(200, 200, 200)
            cv2.rectangle(img, (x1, y1 - 25), (x2, y2 + 25), drawColor, cv2.FILLED)
            xp, yp = x1, y1


        #Drawing mode - Index finger is up
        if fingers[1] and fingers[2] == False:
            time.sleep(0.005)
            cv2.circle(img,(x1,y1),15,drawColor,cv2.FILLED)
            print("Drawing  mode ")
            if xp ==0 and yp ==0:
                xp,yp = x1, y1

            if drawColor ==(200,200,200):
                cv2.line(img, (xp, yp), (x1, y1), canvaColor, eraserThickness)
                cv2.line(imgCanvas, (xp, yp), (x1, y1), canvaColor, eraserThickness)
            else:
                cv2.line(img, (xp,yp),(x1,y1), drawColor, bruchThickness)
                cv2.line(imgCanvas, (xp, yp), (x1, y1), drawColor, bruchThickness)

            xp, yp = x1, y1
        if fingers[1] ==False and fingers[2] == False:
            cv2.rectangle(img, (x1, y1 - 25), (x2, y2 + 25), canvaColor, cv2.FILLED)
           # xp, yp =x1, y1



    #Setting the Heder images
    img[0:125,0:1280] = header
    img = cv2.addWeighted(img,0.5, imgCanvas,0.5,0)
    cv2.imshow("Image", img)
    cv2.imshow("ImageCanvas", imgCanvas)
    cv2.waitKey(1)
