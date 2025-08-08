import cv2

def cartoonify(frame):
    # Converrt to gray and apply median blur
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    gray_blur = cv2.medianBlur(gray, 7)

    # Detect edges using adaptive thresholdin
    edges = cv2.adaptiveThreshold(
        gray_blur, 255, cv2.ADAPTIVE_THRESH_MEAN_C,
        cv2.THRESH_BINARY, blockSize = 9, C = 9
    )

    # Apply bilateral filter to smoothen coors but keep edges sharp
    color = cv2.bilateralFilter(frame, d = 9, sigmaColor=250, sigmaSpace=250)

    # Combine edges and color
    cartoon = cv2.bitwise_and(color, color, mask=edges)
    return cartoon

cap = cv2.VideoCapture(0)

while True:
    ret, frame = cap.read()
    if not ret:
        break

    frame = cv2.flip(frame, 1)
    cartoon_frame = cartoonify(frame)

    cv2.imshow("Cartoonify Yourself!", cartoon_frame)

    # Press "q" to exit
    if cv2.waitKey(1) & 0xFF == ord("q"):
        break

cap.release()
cv2.destroyAllWindows