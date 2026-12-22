import cv2



img = cv2.imread("sample.jfif")



if img is None:
    raise FileNotFoundError("Image not found")


print(img.shape, img.dtype)


print(img[0, 0])  # B, G, R


rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)

gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)



cv2.imshow("My Window", img)
cv2.imshow("My Window", gray)
cv2.imshow("My Window", rgb)
cv2.imshow("My Window", hsv)

# 3. Wait indefinitely (0 ms) for any key press before continuing
cv2.waitKey(0)

# 4. Close all open OpenCV windows and free resources
cv2.destroyAllWindows()