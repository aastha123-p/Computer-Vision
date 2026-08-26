import cv2

image = cv2.imread("squirrel_cls.jpg")

if image is None:
    print("Image not Found")
else: 
    print("Image Loaded Successfully")
    gray = cv2.cvtColor(image,cv2.COLOR_BGR2GRAY)
    cv2.imshow("CV preprocess image",gray) #open the window
    cv2.waitKey(0) #wait for the key 
    cv2.destroyAllWindows() #close the window

    