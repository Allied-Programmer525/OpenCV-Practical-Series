import cv2

camera = cv2.VideoCapture(0)


# Check if camera is opended or not #
if not camera.isOpened():
    print("Camera not opening..")
    exit()
    
while True:
    success , frame = camera.read()
    
    if not success:
        print("Camera cannot read break")
        break
        
    cv2.imshow("My Live Camera",frame)
    
    # Press Q to exit #
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break
    
# Release camera
camera.release()

# Close window
cv2.destroyAllWindows()

print("Camera closed successfully!!")