import cv2 #OpenCV library
import sys #System library to interact with python interpreter and execution environment
s=0 #variable 
if len(sys.argv)>1: #check whether command line arg greater than 1, other video file given true then
    s=sys.argv[1] #the other video file also executed if no video files then s is 0 
source=cv2.VideoCapture(s) #s is 0 so open webcamera
win_name='Camera_preview' #window name
cv2.namedWindow(win_name,cv2.WINDOW_NORMAL) #create window to display video
while cv2.waitKey(1)!=27: #Escape ascii value is 27 
    has_frame,frame=source.read() #has_frame is boolean, frame is actual image
    if not has_frame:
        break
    cv2.imshow(win_name,frame) #diaply in the opencv window
source.release() #releaase camera resource
cv2.destroyWindow(win_name) #closes a particular window