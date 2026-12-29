import cv2
import numpy as np
import matplotlib.pyplot as plt
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
DATA_DIR = BASE_DIR / "data"
RESULT_DIR = BASE_DIR / "results"
RESULT_DIR.mkdir(exist_ok=True)

# Step 1: Load images and Detect Keypoints (using sift)

img1 = cv2.imread(str(DATA_DIR / "img1.jpg"), cv2.IMREAD_GRAYSCALE)
img2 = cv2.imread(str(DATA_DIR / "img2.jpg"), cv2.IMREAD_GRAYSCALE)

if img1 is None or img2 is None:
    raise FileNotFoundError(f"Place img1.jpg and img2.jpg in {DATA_DIR}")

sift = cv2.SIFT_create()

kp1, des1 = sift.detectAndCompute(img1, None)
kp2, des2 = sift.detectAndCompute(img2, None)
if des1 is None or des2 is None:
    raise ValueError("No usable features found in one or both images.")

#Step 2: Create Matches

bf = cv2.BFMatcher(cv2.NORM_L2)
bf_cross = cv2.BFMatcher(cv2.NORM_L2, crossCheck=True)

matches = bf.match(des1,des2)

print("Pipeline A raw matches:", len(matches))

#Step 3: Pipeline A: Distance Filter

def distance_filter(matches, threshold):
    return [m for m in matches if m.distance < threshold]

matches_filtered = distance_filter(matches, threshold = 50)
print("Pipeline A matches after distance filter:", len(distance_filter(matches, threshold = 50)))

#Step 3: Pipeline A: RANSAC and Homography Matrix

RANSAC_THRESH = 3.0
CONFIDENCE = 0.999

if len(matches_filtered) < 4:
    raise ValueError("Pipeline A needs at least four filtered matches.")
pts1 = np.float32([kp1[m.queryIdx].pt for m in matches_filtered])
pts2 = np.float32([kp2[m.trainIdx].pt for m in matches_filtered])
H, mask = cv2.findHomography(pts1, pts2, cv2.RANSAC, ransacReprojThreshold=RANSAC_THRESH,confidence=CONFIDENCE)
if H is None or mask is None:
    raise ValueError("Pipeline A could not estimate a homography.")
mask = mask.flatten()
inl = [m for m, inlier in zip(matches_filtered, mask) if inlier]
out = [m for m, inlier in zip(matches_filtered, mask) if not inlier]

print("This is the Homography Matric",H)
print("Pipeline A Inline matches:", len(inl))
print("Pipeline A Outline matches:", len(out))
print("Pipeline A Inliner ratio:" , len(inl)/len(matches_filtered))

#Step 4: Pipeline B: With Location Filter

x1 = 550
x2 = 1050

filtered_keypoints_1 = []
des1_B_list = []
for kp, d in zip(kp1, des1):
    x = kp.pt[0]
    if x1 < x < x2:
        filtered_keypoints_1.append(kp)
        des1_B_list.append(d)
des1_B = np.array(des1_B_list)

y1 = 500
y2 = 1100

filtered_keypoints_2 = []
des2_B_list = []
for kp, d in zip(kp2, des2):
    x = kp.pt[0]          # still x-coordinate; your y1/y2 are just other bounds
    if y1 < x < y2:
        filtered_keypoints_2.append(kp)
        des2_B_list.append(d)
des2_B = np.array(des2_B_list)

if len(des1_B) < 4 or len(des2_B) < 4:
    raise ValueError("Pipeline B: adjust the image-specific x-coordinate bounds.")
matches_B = bf.match(des1_B, des2_B)

print("Pipeline B raw matches:", len(matches_B))

# Step 4: Pipeline B: With Distance Filter

def distance_filter_B(matches_B, threshold):
    return [m_B for m_B in matches_B if m_B.distance < threshold]

matches_filtered_B = distance_filter_B(matches_B, threshold = 50)

print("Pipeline B matches after distance filter:", len(distance_filter_B(matches_B, threshold = 50)))

if len(matches_filtered_B) < 4:
    raise ValueError("Pipeline B needs at least four filtered matches.")
pts1_B = np.float32([filtered_keypoints_1[m_B.queryIdx].pt for m_B in matches_filtered_B])
pts2_B = np.float32([filtered_keypoints_2[m_B.trainIdx].pt for m_B in matches_filtered_B])
H_B, mask_B = cv2.findHomography(pts1_B, pts2_B, cv2.RANSAC, ransacReprojThreshold=RANSAC_THRESH,confidence=CONFIDENCE)
if H_B is None or mask_B is None:
    raise ValueError("Pipeline B could not estimate a homography.")
mask_B = mask_B.flatten()
inl_B= [m_B for m_B, inlier_B in zip(matches_filtered_B, mask_B) if inlier_B]
out_B = [m_B for m_B, inlier_B in zip(matches_filtered_B, mask_B) if not inlier_B]

print("This is the Homography Matric for Pipeline B",H_B)
print("Pipeline B Inline matches:", len(inl_B))
print("Pipeline B Outline matches:", len(out_B))
print("Pipeline B Inlier ratio:", len(inl_B)/len(matches_filtered_B))

# Step 5: Save the visual comparison (both pipelines).
for filename, left_kp, right_kp, selected in [
    ("homography_A_inliers.jpg", kp1, kp2, inl),
    ("homography_A_outliers.jpg", kp1, kp2, out),
    ("homography_B_inliers.jpg", filtered_keypoints_1, filtered_keypoints_2, inl_B),
    ("homography_B_outliers.jpg", filtered_keypoints_1, filtered_keypoints_2, out_B),
]:
    visible = sorted(selected, key=lambda match: match.distance)[:100]
    if visible:
        img_out = cv2.drawMatches(img1, left_kp, img2, right_kp, visible, None)
        cv2.imwrite(str(RESULT_DIR / filename), img_out)
