
import cv2

image = cv2.imread("sample.jfif")

if image is None:
    raise FileNotFoundError("Image not found")

original = image.copy()
drawing = False
start_point = None

def mouse_callback(event, x, y, flags, param):
    global drawing, start_point, image

    if event == cv2.EVENT_LBUTTONDOWN:
        drawing = True
        start_point = (x, y)

    elif event == cv2.EVENT_MOUSEMOVE:
        if drawing:
            image = original.copy()
            cv2.rectangle(
                image, start_point, (x, y),
                (0, 0, 255), 2
            )

    elif event == cv2.EVENT_LBUTTONUP:
        drawing = False
        cv2.rectangle(
            image, start_point, (x, y),
            (0, 0, 255), 2
        )

cv2.namedWindow("Draw Rectangle")
cv2.setMouseCallback("Draw Rectangle", mouse_callback)

while True:
    cv2.imshow("Draw Rectangle", image)

    key = cv2.waitKey(1) & 0xFF

    if key == ord('r'):
        image = original.copy()  # Reset

    elif key == ord('s'):
        cv2.imwrite("rectangle_output.jpg", image)
        print("Image saved!")

    elif key == 27:  # ESC
        break

cv2.destroyAllWindows()
