import cv2
import numpy as np

# Load image
image = cv2.imread("sample.jpg")

if image is None:
    print("Image not found! Keep sample.jpg in project folder.")
    exit()

# Convert image to HSV
hsv_image = cv2.cvtColor(image, cv2.COLOR_BGR2HSV)

# Create window
cv2.namedWindow("Color Detection Project")

# Slider function
def nothing(x):
    pass

# Create HSV sliders
cv2.createTrackbar("Hue", "Color Detection Project", 0, 179, nothing)
cv2.createTrackbar("Saturation", "Color Detection Project", 0, 255, nothing)
cv2.createTrackbar("Value", "Color Detection Project", 0, 255, nothing)

# Mouse click function
def detect_color(event, x, y, flags, param):

    if event == cv2.EVENT_LBUTTONDOWN:

        b, g, r = image[y, x]
        h, s, v = hsv_image[y, x]

        if v < 50:
            color = "Black"
        elif s < 40 and v > 200:
            color = "White"
        elif s < 40:
            color = "Gray"
        elif h <= 10 or h >= 170:
            color = "Red"
        elif h <= 20:
            color = "Orange"
        elif h <= 34:
            color = "Yellow"
        elif h <= 85:
            color = "Green"
        elif h <= 125:
            color = "Blue"
        elif h <= 150:
            color = "Purple"
        else:
            color = "Pink"

        print("\nRGB Values")
        print("Red:", int(r))
        print("Green:", int(g))
        print("Blue:", int(b))

        print("\nHSV Values")
        print("Hue:", int(h))
        print("Saturation:", int(s))
        print("Value:", int(v))

        print("Detected Color:", color)
        print("----------------------")

# Mouse callback
cv2.setMouseCallback("Color Detection Project", detect_color)

print("Color Detection Project Started!")
print("Click on any color to detect it.")

while True:

    h_value = cv2.getTrackbarPos("Hue", "Color Detection Project")
    s_value = cv2.getTrackbarPos("Saturation", "Color Detection Project")
    v_value = cv2.getTrackbarPos("Value", "Color Detection Project")

    lower = np.array([h_value, s_value, v_value])
    upper = np.array([179, 255, 255])

    mask = cv2.inRange(hsv_image, lower, upper)

    result = cv2.bitwise_and(image, image, mask=mask)

    cv2.imshow("Color Detection Project", result)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cv2.destroyAllWindows()
       