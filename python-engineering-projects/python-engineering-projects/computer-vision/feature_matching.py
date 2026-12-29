import cv2
import numpy as np
import time
import matplotlib.pyplot as plt
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
DATA_DIR = BASE_DIR / "data"
RESULT_DIR = BASE_DIR / "results"
RESULT_DIR.mkdir(exist_ok=True)


# ---------------------------------------------------------
# Step 1: Load images
# ---------------------------------------------------------
img1 = cv2.imread(str(DATA_DIR / "hurricane-harvey_00000122_pre_disaster.png"), cv2.IMREAD_GRAYSCALE)
img2 = cv2.imread(str(DATA_DIR / "hurricane-harvey_00000122_post_disaster.png"), cv2.IMREAD_GRAYSCALE)

# ---------------------------------------------------------
# Step 2: Select detector (change to "ORB" for the other comparison).
DETECTOR = "SIFT"
if img1 is None or img2 is None:
    raise FileNotFoundError(f"Place the pre/post disaster PNGs in {DATA_DIR}.")
if DETECTOR == "SIFT":
    detector = cv2.SIFT_create()
    norm = cv2.NORM_L2
    index_params = dict(algorithm=1, trees=5)
    distance_threshold = 250
elif DETECTOR == "ORB":
    detector = cv2.ORB_create()
    norm = cv2.NORM_HAMMING
    index_params = dict(algorithm=6, table_number=6, key_size=12, multi_probe_level=1)
    distance_threshold = 50
else:
    raise ValueError("DETECTOR must be SIFT or ORB.")
# ---------------------------------------------------------
# Step 3: Detect + compute (with timing)
# ---------------------------------------------------------
t0 = time.time()
kp1, des1 = detector.detectAndCompute(img1, None)
t1 = time.time()
kp2, des2 = detector.detectAndCompute(img2, None)
t2 = time.time()


if des1 is None or des2 is None:
    raise ValueError("Not enough image features for matching.")
print("Keypoints img1:", len(kp1))
print("Keypoints img2:", len(kp2))
print("Descriptor shapes:", des1.shape, des2.shape)

print("Extraction time (img1):", (t1-t0))
print("Extraction time (img2):", (t2-t1))


# ---------------------------------------------------------
# Step 4: Create matchers (BF + crossCheck + FLANN)
# ---------------------------------------------------------


# BF normal matcher
# (For SIFT → NORM_L2, For ORB → NORM_HAMMING)
bf = cv2.BFMatcher(norm)


# BF symmetry check matcher
bf_cross = cv2.BFMatcher(norm, crossCheck=True)


# FLANN matcher
# algorithm = type of search structure (1 = KDTree, 6 = LSH)
# trees = number of trees (more trees → slower but more accurate)
# checks = how many leaf nodes to search (higher = better accuracy)
flann = cv2.FlannBasedMatcher(
    indexParams = index_params,
    searchParams = dict(checks=50)
)


# ---------------------------------------------------------
# Step 5: Perform matching (raw outputs)
# ---------------------------------------------------------

# Best match for each descriptor
matches_bf = bf.match(des1, des2)
print("Raw Matches:", len(matches_bf))


# Two best matches (m,n) for each descriptor
knn_bf = bf.knnMatch(des1, des2, k=2)


# FLANN single best match (approximate)
matches_flann = flann.match(des1, des2)
print("Raw Matches:Flann", len(matches_flann))


# FLANN two best matches (approximate)
knn_flann = flann.knnMatch(des1, des2, k=2)

# ---------------------------------------------------------
# Step 6: Filtering methods
# ---------------------------------------------------------

# Distance Threshold
# Typical range:
#   SIFT: 150–300
#   ORB:  20–60
def distance_filter(matches, threshold):
    filtered = [m for m in matches if m.distance < threshold]
    print("distance filter:", len(filtered))
    return filtered


# Lowe’s Ratio Test (m.distance < ratio * n.distance)
# Typical range: 0.6–0.8
def ratio_test(knn_matches, ratio=0.75):
    good = []
    for m_n in knn_matches:
        if len(m_n) < 2:
            continue
        m, n = m_n
        if m.distance < ratio * n.distance:
            good.append(m)
    print("ratio test:", len(good))
    return good


# Symmetry Check: already done using BFMatcher crossCheck=True
matches_sym = bf_cross.match(des1, des2)
print("matches_sym", len(matches_sym))


# ---------------------------------------------------------
# Step 7: Compare filtering methods and save visualizations.
comparisons = {
    "bf_raw": matches_bf,
    "bf_distance": distance_filter(matches_bf, distance_threshold),
    "bf_ratio": ratio_test(knn_bf, ratio=0.75),
    "bf_symmetry": matches_sym,
    "flann_raw": matches_flann,
    "flann_distance": distance_filter(matches_flann, distance_threshold),
    "flann_ratio": ratio_test(knn_flann, ratio=0.75),
}
for method, chosen_matches in comparisons.items():
    print(f"{DETECTOR} {method}: {len(chosen_matches)} candidates")
    # Limit the visualization, not the reported candidate count.
    visible_matches = sorted(chosen_matches, key=lambda match: match.distance)[:100]
    if visible_matches:
        img_out = cv2.drawMatches(img1, kp1, img2, kp2, visible_matches, None)
        cv2.imwrite(str(RESULT_DIR / f"{DETECTOR.lower()}_{method}.png"), img_out)
