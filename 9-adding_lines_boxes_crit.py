import cv2

img = cv2.imread("sample.jfif")

# Rectangle
cv2.rectangle(img, (300, 100), (250, 200), (0, 255, 0), 2)

# Line
cv2.line(img, (50, 250), (300, 250), (255, 0, 0), 3)

# Circle
cv2.circle(img, (150, 150), 40, (255, 0, 0), 2)

# Text
cv2.putText(img, "digiboost", (500, 500),
            cv2.FONT_HERSHEY_SIMPLEX, 1,
            (255, 255, 0), 2)

cv2.imshow("Image Drawing", img)
cv2.waitKey(0)
cv2.destroyAllWindows()