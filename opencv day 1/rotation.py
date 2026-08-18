import cv2
image_to_rotate = cv2.imread("squirrel_cls.jpg")

if image_to_rotate is None:
    print("Image not found")
else:
    (h,w) = image_to_rotate.shape[:2]
    center = (w//2,h//2)
    M = cv2.getRotationMatrix2D(center,90,1.0)
    rotated = cv2.warpAffine(image_to_rotate,M,(w,h))
    cv2.imshow("Orginal",image_to_rotate)
    cv2.imshow("Rotated Img",rotated)
    cv2.waitKey(0)
    cv2.destroyAllWindows()
    cv2.imwrite("output_rotation.jpg",rotated)

    flip_image = cv2.flip(image_to_rotate,1)
    cv2.imshow("Flipped Img",flip_image)
    cv2.waitKey(0)
    cv2.destroyAllWindows()
    cv2.imwrite("output_flipped.jpg",flip_image)
