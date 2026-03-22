import cv2
import numpy as np
import pandas as pd

# ---------------------------
# USER INPUT
# ---------------------------
image_path = "spray.png"
pixel_to_micron = 2.5  # calibration factor (IMPORTANT)

# ---------------------------
# LOAD IMAGE
# ---------------------------
img = cv2.imread(image_path)
gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

# ---------------------------
# PREPROCESSING
# ---------------------------
# Smooth to reduce noise
blur = cv2.GaussianBlur(gray, (5, 5), 0)

# Threshold (try Otsu or adaptive if needed)
_, thresh = cv2.threshold(blur, 0, 255, 
                          cv2.THRESH_BINARY_INV + cv2.THRESH_OTSU)

# ---------------------------
# MORPHOLOGICAL CLEANUP
# ---------------------------
kernel = np.ones((3, 3), np.uint8)
clean = cv2.morphologyEx(thresh, cv2.MORPH_OPEN, kernel, iterations=2)

# ---------------------------
# FIND CONTOURS (DROPLETS)
# ---------------------------
contours, _ = cv2.findContours(clean, cv2.RETR_EXTERNAL, 
                               cv2.CHAIN_APPROX_SIMPLE)

results = []

for i, cnt in enumerate(contours):
    area_px = cv2.contourArea(cnt)

    # Filter noise (tune this)
    if area_px < 20:
        continue

    # Equivalent diameter (circle with same area)
    diameter_px = np.sqrt(4 * area_px / np.pi)

    # Convert to physical units
    area_um2 = area_px * (pixel_to_micron ** 2)
    diameter_um = diameter_px * pixel_to_micron

    results.append({
        "Drop_ID": i,
        "Area_px": area_px,
        "Diameter_px": diameter_px,
        "Area_um2": area_um2,
        "Diameter_um": diameter_um
    })

    # Draw contour + diameter
    (x, y), radius = cv2.minEnclosingCircle(cnt)
    cv2.circle(img, (int(x), int(y)), int(radius), (0,255,0), 2)

# ---------------------------
# SAVE RESULTS
# ---------------------------
df = pd.DataFrame(results)
df.to_csv("droplet_measurements.csv", index=False)

# ---------------------------
# SHOW IMAGE
# ---------------------------
cv2.imshow("Detected Drops", img)
cv2.waitKey(0)
cv2.destroyAllWindows()

print(df.head())
print(f"Total droplets detected: {len(df)}")
