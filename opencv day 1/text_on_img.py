import cv2
text_on_image = cv2.imread("squirrel_cls.jpg")
if text_on_image is None:
    print("No image found") 
else:
    text = "Squirrel"
    org = (250, 250)
    font = cv2.FONT_HERSHEY_SIMPLEX
    fontScale = 1
    color = (255, 0, 0)
    thickness = 2
    texted_image = cv2.putText(text_on_image, text, org, font, fontScale, color, thickness, )
    circled_image = cv2.circle(texted_image, (250, 250), 100, (0, 255, 0), 5)
    cv2.imshow("Texted Img", texted_image)
    cv2.waitKey(0)
    cv2.destroyAllWindows()
    cv2.imwrite("texted_img_output.jpg", texted_image,circled_image)
    
    