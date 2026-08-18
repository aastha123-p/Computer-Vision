import cv2
image_to_Crop = cv2.imread("squirrel_cls.jpg")
if image_to_Crop is None:
    print("image is not found")
else:
    cropped = image_to_Crop[250:400,250:500]
    cv2.imshow("Orginal Img", image_to_Crop)
    cv2.imshow("Cropped Img",cropped)
    cv2.waitKey(0)
    cv2.destroyAllWindows()
    cv2.imwrite("Cropped_output_img.jpg",cropped)
