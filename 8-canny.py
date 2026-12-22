import cv2



img = cv2.imread("sample.jfif")

gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

edges = cv2.Canny(gray, 80, 160)



cv2.imshow("egdes image", edges)
cv2.waitKey(0)
cv2.destroyAllWindows()