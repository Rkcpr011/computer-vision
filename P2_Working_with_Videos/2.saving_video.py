import cv2

# opening camera clicking the record button ,  showing the video and saving it

camera=cv2.VideoCapture(0)

width=int(camera.get(cv2.CAP_PROP_FRAME_WIDTH))  # to get  the video camera width--needed for gluing
height=int(camera.get(cv2.CAP_PROP_FRAME_HEIGHT)) #to get the video camera height--needed for gluing 

codec=cv2.VideoWriter_fourcc(*'XVID') # how to glue together all thr frame of video
recorder=cv2.VideoWriter("myvideo.mp4", codec , 20 , (width,height))   #This creates a video file object. think of it like --“Open a file and prepare it to receive frames.”

while True:
    success, frame= camera.read()  # ret=true/false frame ==image , kya frame aa rha hai ki nhi??

    if not success:
        print('could not read the frames')
        break
    
    recorder.write(frame)
    cv2.imshow("recording live", frame)
    if cv2.waitKey(1) & 0xFF==ord('q'):   # wait till 1 ms , and clicking q will break the loop
        print("quitting")
        break

camera.release()
recorder.release()
cv2.destroyAllWindows()