import cv2
import numpy as np

# ---------------- LOAD IMAGE ---------------- #
image_path = "ssr.jpg"  # Replace with your image path
image = cv2.imread(image_path)

if image is None:
    print("Error: Image not found")
    exit()

cv2.imshow("Original Image", image)

# ---------------- IMAGE ENHANCEMENT ---------------- #

# Convert to grayscale
gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
cv2.imshow("Grayscale Image", gray)

# Gaussian Blur (Noise Reduction)
blur = cv2.GaussianBlur(gray, (5, 5), 0)
cv2.imshow("Blurred Image", blur)

# Edge Detection
edges = cv2.Canny(blur, 50, 150)
cv2.imshow("Edge Detection", edges)

# ---------------- FACE DETECTION ---------------- #

# Load Haar Cascade Classifier
face_cascade = cv2.CascadeClassifier(
    cv2.data.haarcascades + "haarcascade_frontalface_default.xml"
)

faces = face_cascade.detectMultiScale(
    gray,
    scaleFactor=1.3,
    minNeighbors=5
)

# Draw rectangles around faces
for (x, y, w, h) in faces:
    cv2.rectangle(image, (x, y), (x+w, y+h), (0, 255, 0), 2)

cv2.imshow("Face Detection", image)

# ---------------- SAVE OUTPUT ---------------- #
cv2.imwrite("enhanced_output.jpg", image)

print(f"Faces detected: {len(faces)}")

# ---------------- EXIT ---------------- #
cv2.waitKey(0)
cv2.destroyAllWindows()
