import cv2

# use of VideoCapture:
# cap = cv2.VideoCapture(0)   # o for same computer 1 for external source.
# or
# cap = cv2.VideoCapture("video.mp4") for downloaded video

cap=cv2.VideoCapture(0)

while True:
    ret , frame= cap.read()  # ret=true/false frame ==image , kya frame aa rha hai ki nhi??

    if not ret:
        print('could not read the frames')
        break

    cv2.imshow("webcam feed", frame)
    if cv2.waitKey(1) & 0xFF==ord('q'):   # wait till 1 ms , and clicking q will break the loop
        print("quitting")
        break

print(frame.shape)
cap.release()
cv2.destroyAllWindows()