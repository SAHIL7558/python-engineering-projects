import cv2
import numpy as np
import matplotlib.pyplot as plt
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
DATA_DIR = BASE_DIR / "data"
RESULT_DIR = BASE_DIR / "results"
RESULT_DIR.mkdir(exist_ok=True)

img1_A = cv2.imread(str(DATA_DIR / "img1_A.jpg"), cv2.IMREAD_COLOR)
img2_A = cv2.imread(str(DATA_DIR / "img2_A.jpg"), cv2.IMREAD_COLOR)
#img1_A = cv2.imread(str(DATA_DIR / "img1_B.jpg"), cv2.IMREAD_COLOR)
#img2_A = cv2.imread(str(DATA_DIR / "img2_B.jpg"), cv2.IMREAD_COLOR)
#img1_A = cv2.imread(str(DATA_DIR / "img1_C.jpg"), cv2.IMREAD_COLOR)
#img2_A = cv2.imread(str(DATA_DIR / "img2_C.jpg"), cv2.IMREAD_COLOR)

if img1_A is None or img2_A is None:
    raise FileNotFoundError(f"Place img1_A.jpg and img2_A.jpg in {DATA_DIR}.")

sift = cv2.SIFT_create()

kp1, des1 = sift.detectAndCompute(img1_A, None)
kp2, des2 = sift.detectAndCompute(img2_A, None)
if des1 is None or des2 is None:
    raise ValueError("No usable SIFT features found in one or both images.")

bf = cv2.BFMatcher(cv2.NORM_L2)
bf_cross = cv2.BFMatcher(cv2.NORM_L2, crossCheck=True)

matches = bf.match(des1,des2)

chosen_matches = matches
img_out = cv2.drawMatches(img1_A, kp1, img2_A, kp2, chosen_matches, None)
img_sift = cv2.drawKeypoints(img1_A, kp1, None)
img_sift_1 = cv2.drawKeypoints(img2_A, kp2, None)
cv2.imwrite(str(RESULT_DIR / "matches_A.jpg"), img_out)
cv2.imwrite(str(RESULT_DIR / "keypoints_A.jpg"), img_sift)
cv2.imwrite(str(RESULT_DIR / "keypoints_A_2.jpg"), img_sift_1)
#cv2.imwrite(str(RESULT_DIR / "matches_B.jpg"), img_out)
#cv2.imwrite(str(RESULT_DIR / "matches_C.jpg"), img_out)
RANSAC_THRESH = 3.0
CONFIDENCE = 0.999

if len(matches) < 4:
    raise ValueError("At least four matches are required.")
pts1 = np.float32([kp1[m.queryIdx].pt for m in matches])
pts2 = np.float32([kp2[m.trainIdx].pt for m in matches])

H, mask = cv2.findHomography(
    pts2,
    pts1,
    cv2.RANSAC,
    ransacReprojThreshold=RANSAC_THRESH,
    confidence=CONFIDENCE
)
if H is None or mask is None:
    raise ValueError("Could not estimate a homography.")
inl = [m for m, inlier in zip(matches, mask.ravel()) if inlier]

print("This is the Homography Matric",H)
print("Pipeline A Inline matches:", len(inl))
print("Pipeline A Inliner ratio:" , len(inl)/len(matches))
print("This is the RANSAC threshold used", RANSAC_THRESH)
print("SIFT was used")

h1, w1 = img1_A.shape[:2]
h2, w2 = img2_A.shape[:2]

canvas_w = w1 + w2
canvas_h = h1 + h2
canvas_w_fin = (w1 + w2)
canvas_h_fin = max(h1, h2)

warped2 = cv2.warpPerspective(img2_A, H, (canvas_w, canvas_h))

cv2.imwrite(str(RESULT_DIR / "wraped_A.jpg"), warped2)
#cv2.imwrite(str(RESULT_DIR / "wraped_B.jpg"), warped2)
#cv2.imwrite(str(RESULT_DIR / "wraped_C.jpg"), warped2)

warped_final = cv2.warpPerspective(img2_A, H, (canvas_w_fin, canvas_h_fin))
cv2.imwrite(str(RESULT_DIR / "wraped_final_canvas_A.jpg"), warped_final)
#cv2.imwrite(str(RESULT_DIR / "wraped_final_canvas_B.jpg"), warped_final)
#cv2.imwrite(str(RESULT_DIR / "wraped_final_canvas_C.jpg"), warped_final)

result_A = warped_final.copy()
result_A[0:h1, 0:w1] = img1_A
cv2.imwrite(str(RESULT_DIR / "pair1_stitch_A.jpg"), result_A)
#cv2.imwrite(str(RESULT_DIR / "pair1_stitch_B.jpg"), result_A)
#cv2.imwrite(str(RESULT_DIR / "pair1_stitch_C.jpg"), result_A)

offset_x = 175
offset_y = 0

result_B = warped_final.copy()
result_B[offset_y:offset_y + h1, offset_x:offset_x + w1] = img1_A
cv2.imwrite(str(RESULT_DIR / "pair1_stitch_offset_A.jpg"), result_B)
#cv2.imwrite(str(RESULT_DIR / "pair1_stitch_offset_B.jpg"), result_B)
#cv2.imwrite(str(RESULT_DIR / "pair1_stitch_offset_C.jpg"), result_B)

# The original notebook averaged pixels after image 1 had already
# overwritten the overlap in result_A. Use the unmodified warped image
# and a validity mask so the two comparison methods blend both images.
valid_warp = cv2.warpPerspective(
    np.ones((h2, w2), dtype=np.uint8),
    H, (canvas_w_fin, canvas_h_fin), flags=cv2.INTER_NEAREST
).astype(bool)
overlap = valid_warp[:h1, :w1]
left = img1_A.astype(float)
right = warped_final[:h1, :w1].astype(float)

def blend_result(weights):
    output = result_A.copy()
    weights = np.broadcast_to(weights, (h1, w1, 1))
    blended = left * weights + right * (1.0 - weights)
    view = output[:h1, :w1]
    view[overlap] = np.clip(blended[overlap], 0, 255).astype(np.uint8)
    return output

resultsB = blend_result(np.full((1, 1, 1), 0.5))
cv2.imwrite(str(RESULT_DIR / "Simple_Avg_A.jpg"), resultsB)

# Feather across the extent of the actual overlap.
columns = np.flatnonzero(overlap.any(axis=0))
if columns.size:
    lo, hi = columns[0], columns[-1]
    full_weights = np.clip(1.0 - (np.arange(w1) - lo) / max(hi - lo, 1), 0, 1)
    half_weights = np.clip(1.0 - (np.arange(w1) - lo) / max((hi - lo)/2, 1), 0, 1)
    results_w = blend_result(full_weights.reshape(1, w1, 1))
    results_w1 = blend_result(half_weights.reshape(1, w1, 1))
    cv2.imwrite(str(RESULT_DIR / "Lin_Feather_A.jpg"), results_w)
    cv2.imwrite(str(RESULT_DIR / "Lin_Feather_A_2.jpg"), results_w1)
else:
    print("No overlap in the selected canvas; check the input pair.")
