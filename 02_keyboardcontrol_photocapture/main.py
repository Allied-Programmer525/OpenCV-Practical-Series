import cv2
import os

camera = cv2.VideoCapture(0)
os.makedirs("captures",exist_ok=True)


# Photo count
photo_count = 1

# Check if camera is opended or not #
if not camera.isOpened():
    print("Error")
    exit()
    
while True:
    success,frame = camera.read()
    
    if not success:
        print("Error")
        break

    cv2.imshow("Live Camera",frame)
    
    # Press q to exit
    key = cv2.waitKey(1) & 0xFF 
    
    if key == ord('s'):
        filename = f"captures/photo_{photo_count}.jpg"
        
        cv2.imwrite(filename,frame)
        
        print("Photo saved :: ",filename)
        
        photo_count+=1
    
    elif key == ord('q'):
        break
    
# Release camera
camera.release()

# Close all windows opened by opencv
cv2.destroyAllWindows()