import cv2
image_to_draw_line = cv2.imread("squirrel_cls.jpg")
if image_to_draw_line is None:
    print("No image found")
else:
    pt1 = (50,100)
    pt2 = (300,100)
    color = (0,0,255)
    thickness = 5
    lined_image = cv2.line(image_to_draw_line,pt1,pt2,color,thickness)
    cv2.imshow("Lined Img",lined_image)
    cv2.waitKey(0)
    cv2.destroyAllWindows()
    cv2.imwrite("lined_img_output.jpg",lined_image)
    