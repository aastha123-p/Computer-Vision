import cv2

image = cv2.imread("squirrel_cls.jpg")

if image is None:
    print("Image not Found")
else: 
    print("Image Loaded Successfully")
    cv2.imshow("CV preprocess image",image) #open the window
    cv2.waitKey(0) #wait for the key 
    cv2.destroyAllWindows() #close the window
    success = cv2.imwrite("output_cv_py_img.png",image) #To save output img
    if success:
        print("Image saved successfully as 'output_cv_py_img.png'")
    else: 
        print("Failed to save image ")
    # To get Image Dimensions
    h,w,c = image.shape
    print(f"Image Loaded : \n Height: {h} \n Width: {w} \n Channels: {c}")