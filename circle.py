import cv2
img_draw_cir = cv2.imread("squirrel_cls.jpg")
if img_draw_cir is None:
    print("No image found")
else:

    center_coordinates = (250, 250)
    radius = 100
    color = (0, 255, 0)
    thickness = 5
    circled_image = cv2.circle(img_draw_cir, center_coordinates, radius, color, thickness)
    cv2.imshow("Circled Img", circled_image)
    cv2.waitKey(0)
    cv2.destroyAllWindows()
    cv2.imwrite("circled_img_output.jpg", circled_image)
    