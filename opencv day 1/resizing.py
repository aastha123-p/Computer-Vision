import cv2
Image_two = cv2.imread("squirrel_cls.jpg")

if Image_two is None:
    print("No Image Found")
else:
    resized = cv2.resize(Image_two,(300,300))
    
    cv2.imshow("Resized CV Img",resized)
    cv2.waitKey(0)
    cv2.destroyAllWindows()
    cv2.imwrite("Resized_img_output.jpg",resized)