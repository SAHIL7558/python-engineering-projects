import cv2
import numpy as np
import matplotlib.pyplot as plt
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
DATA_DIR = BASE_DIR / "data"
RESULT_DIR = BASE_DIR / "results"
RESULT_DIR.mkdir(exist_ok=True)


# --- Step 1: Read the image ---
img = cv2.imread(str(DATA_DIR / "space.jpg"), cv2.IMREAD_GRAYSCALE)

# TODO: Try IMREAD_COLOR instead.
# Then print img.shape for both cases and describe what changes.
# What does the shape tell you about the number of channels (grayscale vs color)?
# Example: print(img.shape)
img_color = cv2.imread(str(DATA_DIR / "space.jpg"), cv2.IMREAD_COLOR)
if img is None or img_color is None:
    raise FileNotFoundError(f"Place space.jpg in {DATA_DIR}")
print("Grayscale shape:", img.shape)
print("Color shape:", img_color.shape)

# --- Step 2: Create SIFT detector ---
# TODO: Find how to create a SIFT detector object in the docs.
sift = cv2.SIFT_create()

# --- Step 3: Detect keypoints and descriptors ---
# TODO: Look up how to detect and compute both at once.
keypoints_sift, descriptors_sift = sift.detectAndCompute(img, None)

# --- Step 4: Print some info ---
print("Number of keypoints (SIFT):", len(keypoints_sift))
if descriptors_sift is None:
    raise ValueError("No SIFT features found; try a more textured image.")
print("Descriptor shape (SIFT):", descriptors_sift.shape)

# --- Step 5: Draw SIFT keypoints ---
# TODO: Look up drawKeypoints function in docs.
# Search what flags can be used (hint: something about “rich keypoints”).
# Design your own color for SIFT visualization using an RGB tuple, e.g., (R, G, B).
# Write in your report what color it represents and how you designed it.
img_sift = cv2.drawKeypoints(img, keypoints_sift, None, (255, 255, 0)) #cyan

# Save the output image.
cv2.imwrite(str(RESULT_DIR / 'sift_keypoints.jpg'), img_sift)

# --- Step 6: Create ORB detector ---
# TODO: Find ORB_create and its parameters (e.g., nfeatures).
# Hint: A common starting value is around 500, but try different values (like 100, 1000)
# and describe how changing this number affects the number of detected keypoints.
orb = cv2.ORB_create(nfeatures=500)

# --- Step 7: Detect and compute with ORB ---
keypoints_orb, descriptors_orb = orb.detectAndCompute(img, None)

print("Number of keypoints (ORB):", len(keypoints_orb))
if descriptors_orb is None:
    raise ValueError("No ORB features found; try a more textured image.")
print("Descriptor shape (ORB):", descriptors_orb.shape)

# --- Step 8: Draw ORB keypoints ---
# TODO: Draw keypoints using a different RGB color than SIFT.
# You must also add appropriate flags for drawing.
# Explain what color you chose and why.
img_orb = cv2.drawKeypoints(img, keypoints_orb, None, (255, 0, 255)) #magenta
cv2.imwrite(str(RESULT_DIR / 'orb_keypoints.jpg'), img_orb)

# --- Step 9: Top 50 strongest keypoints ---
# TODO: Use the Python function "sorted" to sort keypoints by their response value.
# You must Google what sorted() does and how to use the "key" parameter.
# "response" measures how strong or distinctive a detected feature is — higher = stronger feature.
# Then select the top 50 keypoints for both SIFT and ORB and visualize them.
# Save the resulting images as 'sift_top50.jpg' and 'orb_top50.jpg'.
# Sort keypoints by response (strength), highest first
keypoints_sift_sorted = sorted(keypoints_sift, key=lambda kp: kp.response, reverse=True)

top50_sift = keypoints_sift_sorted[:50]

img_sift_top50 = cv2.drawKeypoints(img, top50_sift, None, (255, 255, 0), flags=cv2.DRAW_MATCHES_FLAGS_DRAW_RICH_KEYPOINTS)

cv2.imwrite(str(RESULT_DIR / 'sift_top50.jpg'), img_sift_top50)

keypoints_orb_sorted = sorted(keypoints_orb, key=lambda kp: kp.response, reverse=True)

top50_orb = keypoints_orb_sorted[:50]

img_orb_top50 = cv2.drawKeypoints(img, top50_orb, None, (255, 0, 255), flags=cv2.DRAW_MATCHES_FLAGS_DRAW_RICH_KEYPOINTS)

cv2.imwrite(str(RESULT_DIR / 'orb_top50.jpg'), img_orb_top50)

# --- Step 10: Print and explain descriptors ---
# Print the first few descriptor values for each method.
# Example: print(descriptors_sift[:2]) and print(descriptors_orb[:2])
# In your report, explain what these descriptor values represent and how they differ.
print("First 2 SIFT descriptors:\n", descriptors_sift[:2])
print("First 2 ORB descriptors:\n", descriptors_orb[:2])

# --- Step 11: Visualize one descriptor vector ---
# TODO: Use matplotlib to create a bar chart of one descriptor vector.
# Hint: Search “matplotlib bar chart site:matplotlib.org”
# Also check how to install matplotlib if you don’t have it installed.
# (Hint: pip install matplotlib)
# Save the figure as 'sift_descriptor_plot.jpg'.

one_descriptor = descriptors_sift[0]

plt.figure()
plt.bar(np.arange(len(one_descriptor)), one_descriptor)
plt.xlabel('Descriptor index')
plt.ylabel('Value')
plt.title('SIFT descriptor vector (keypoint 0)')
plt.tight_layout()
plt.savefig(str(RESULT_DIR / 'sift_descriptor_plot.jpg'))
plt.show()
plt.close()
