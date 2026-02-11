import cv2
import pytesseract
import os

# If needed, set Tesseract path (only if not added to PATH)
pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"

# Load the drawing image
image_path = "../output/drawings/drawing.png"
img = cv2.imread(image_path)

if img is None:
    print("Image not found!")
    exit()

# Convert to grayscale
gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

# Invert image (white background, black text)
gray = cv2.bitwise_not(gray)

# Apply threshold to make it pure black & white
_, thresh = cv2.threshold(gray, 150, 255, cv2.THRESH_BINARY)

# Make strokes thicker (improves OCR)
kernel = cv2.getStructuringElement(cv2.MORPH_RECT, (3,3))
thresh = cv2.dilate(thresh, kernel, iterations=1)

# OCR configuration (better for handwriting)
custom_config = r'--oem 3 --psm 6'

text = pytesseract.image_to_string(thresh, config=custom_config)

print("\nRecognized Text:")
print("-------------------")
print(text)

# Save recognized text
os.makedirs("../output/text", exist_ok=True)

with open("../output/text/recognized_text.txt", "w") as f:
    f.write(text)

print("\nSaved to: ../output/text/recognized_text.txt")

# Optional: Show processed image for debugging
cv2.imshow("Processed Image for OCR", thresh)
cv2.waitKey(0)
cv2.destroyAllWindows()
