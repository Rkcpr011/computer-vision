
import cv2  # Import OpenCV library

# 1) Load the pre-trained Haar Cascade classifier for frontal face detection.
#    OpenCV ships with several cascades; cv2.data.haarcascades points to their folder.
face_cascade = cv2.CascadeClassifier('D:\MyWorkspace\Semester-II\ComputerVision\P6_FaceAndObjectDetection\haarcascade_frontalface_default.xml')

# 2) Read the input image from disk.
#    Make sure 'people.jpg' exists in the working directory, or use a full path.

# img = cv2.imread("people.jpg")
cap=cv2.VideoCapture(0)
while True:
    ret,frame=cap.read()
# 3) Convert the image to grayscale.
#    Haar cascades work on intensity (luminance) rather than color, which is faster and more robust.
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

# 4) Run the face detector.
#    - gray: the grayscale image to process.
#    - scaleFactor: how much the image size is reduced at each image scale.
#      Smaller (e.g., 1.05) = more accurate but slower; larger (e.g., 1.3) = faster but may miss small faces.
#    - minNeighbors: how many neighbors each candidate rectangle should have to be retained.
#      Higher value = fewer detections but better quality (less false positives).
#    - minSize: minimum possible face size; detections smaller than this are ignored.
    faces = face_cascade.detectMultiScale(
    gray,
    scaleFactor=1.1,
    minNeighbors=5,
    minSize=(30, 30)) 

# 5) Loop through all detected faces and draw green rectangles on the original (color) image.
#    Each 'face' is (x, y, w, h): top-left corner (x, y) and width/height (w, h).

    for (x, y, w, h) in faces:
         cv2.rectangle(frame, (x, y), (x + w, y + h), (0, 255, 0), thickness=2)

# 6) Display the result in a window titled "Face Detection".
    cv2.imshow("Face Detection", frame)

# 7) Wait indefinitely for a key press (0 ms = infinite). Press any key to close.
    if cv2.waitKey(1) & 0Xff==ord('q'):
         break
# 8) (Optional but recommended) Destroy all OpenCV windows to free GUI resources.
    cap.release()
    cv2.destroyAllWindows()
