import math

import cv2
import mediapipe as mp
import time
import math




# Classe handDetector :
# Cette classe permet de détecter et suivre les mains dans une image ou une vidéo en utilisant MediaPipe.
# - __init__ : initialise l'objet de détection des mains avec les paramètres suivants :
#     - mode : si True, traite chaque image comme une image statique (utile pour des images fixes)
#     - maxHands : nombre maximum de mains à détecter
#     - detectionCon : confiance minimale pour la détection des mains
#     - trackCon : confiance minimale pour le suivi des mains
# - findHands(img, draw=True) : détecte les mains sur l'image fournie et dessine les points clés et connexions
#   si draw=True, puis retourne l'image annotée.

class handDetector():
    def __init__(self, mode=False, maxHands=2, detectionCon=0.5, trackCon=0.5, tipIds=[4,8,12,16,20]):
        self.mode = mode
        self.maxHands = maxHands
        self.detectionCon = detectionCon
        self.trackCon = trackCon

        self.mpHands = mp.solutions.hands
        self.hands = self.mpHands.Hands(
            static_image_mode=self.mode,
            max_num_hands=self.maxHands,
            min_detection_confidence=self.detectionCon,
            min_tracking_confidence=self.trackCon
        )
        self.mpDraw = mp.solutions.drawing_utils
        self.tipIds = tipIds

    def findHands(self, img,draw=True):
        imgRGB = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
        self.results = self.hands.process(imgRGB)
        # print(results.multi_hand_landmarks)
        if self.results.multi_hand_landmarks:
            for handLms in self.results.multi_hand_landmarks:
                   self.mpDraw.draw_landmarks(img, handLms, self.mpHands.HAND_CONNECTIONS) if draw else 0.0
        return  img

    def findPosition(self, img, handNo=0, draw= True  ):
        self.lmList = []
        if self.results.multi_hand_landmarks:
            myHand = self.results.multi_hand_landmarks[handNo]
            for id, lm in enumerate(myHand.landmark):
                  # print(id,lm)
                  h, w, c = img.shape
                  cx, cy = int(lm.x * w), int(lm.y * h)
                  #print(id, cx, cy)
                  self.lmList.append([id, cx, cy])
                  cv2.circle(img, (cx, cy), 7, (255, 0, 0), cv2.FILLED) if draw else 0.0

        return self.lmList

    def findBox(self, img, handNo=0, draw=True):
        """Retourne la boîte englobante de la main."""
        xList = []
        yList = []

        if self.results.multi_hand_landmarks:
            myHand = self.results.multi_hand_landmarks[handNo]
            for lm in myHand.landmark:
                h, w, c = img.shape
                cx, cy = int(lm.x * w), int(lm.y * h)
                xList.append(cx)
                yList.append(cy)

            if xList and yList:  # s'assurer qu'il y a des points
                xmin, xmax = min(xList), max(xList)
                ymin, ymax = min(yList), max(yList)
                bbox = xmin, ymin, xmax, ymax

                if draw:
                    cv2.rectangle(img, (xmin - 20, ymin - 20), (xmax + 20, ymax + 20),
                                  (0, 255, 0), 2)
                return bbox

        return None

    def fingerUp(self,direction=True):
        fingers = []
        # Thumb
        if direction :
            if self.lmList[self.tipIds[0]][1] > self.lmList[self.tipIds[0] - 1][1]:
                fingers.append(1)
            else:
                fingers.append(0)
            # 4 fingers
            for id in range(1, 5):
                if self.lmList[self.tipIds[id]][2] < self.lmList[self.tipIds[id] - 2][2]:
                    fingers.append(1)
                else:
                    fingers.append(0)
            return fingers
        else:
            if self.lmList[self.tipIds[0]][1] < self.lmList[self.tipIds[0] - 1][1]:
                fingers.append(1)
            else:
                fingers.append(0)
            # 4 fingers
            for id in range(1, 5):
                if self.lmList[self.tipIds[id]][2] > self.lmList[self.tipIds[id] - 2][2]:
                    fingers.append(1)
                else:
                    fingers.append(0)
            return fingers
    def fingerDistance(self, p1,p2, img, draw=True,r=15, t=3):
        x1,y1 = self.lmList[p1][1:]
        x2,y2 = self.lmList[p2][1:]
        cx, cy = (x1+x2) //2, (y1+y2) //2

        if draw:
            cv2.line(img, (x1,y1),(x2,y2),(255,0,255),t)
            cv2.circle(img, (x1, y1), r, (255, 0, 255), cv2.FILLED)
            cv2.circle(img, (x2, y2), r, (255, 0, 255), cv2.FILLED)
        length= math.hypot(x2-x1,y2-y1)

        return length, img, [x1,y1,x2,y2,cx,cy]



def main():
    pTime = 0
    cTime = 0
    cap = cv2.VideoCapture(0)
    detector = handDetector()
    while True:
        success, img = cap.read()
        img = detector.findHands(img)
        lmList = detector.findPosition(img)
        print(lmList[4]) if len(lmList) !=0 else 0.0

        cTime = time.time()
        fps = 1 / (cTime - pTime)
        pTime = cTime

        cv2.putText(img, str(int(fps)), (10, 70), cv2.FONT_HERSHEY_PLAIN, 3, (255, 0, 255), 3)

        cv2.imshow("Image", img)
        cv2.waitKey(1)

if __name__ == "__main__":
    main()