import cv2
img_to_blur = cv2.imread("squirrel_cls.jpg")
if img_to_blur is None:
    print("No image found")
else:
    blurred_image = cv2.GaussianBlur(img_to_blur, (15, 15), 0)
    cv2.imshow("Original Img", img_to_blur)
    cv2.imshow("Blurred Img", blurred_image)
    cv2.waitKey(0)
    cv2.destroyAllWindows()
    cv2.imwrite("blurred_img_output.jpg", blurred_image)
    