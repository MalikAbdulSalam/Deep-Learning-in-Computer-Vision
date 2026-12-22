import cv2



img = cv2.imread("sample.jfif")



if img is None:
    raise FileNotFoundError("Image not found")


hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)

cv2.imwrite("output.png", hsv)
cv2.waitKey(0)
cv2.destroyAllWindows()