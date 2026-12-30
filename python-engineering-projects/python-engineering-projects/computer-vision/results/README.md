## Results

### Feature Detection (`feature_detection.py`)

Comparison of keypoints detected using SIFT and ORB.

| SIFT | ORB |
| --- | --- |
| ![SIFT](sift_keypoints.PNG) | ![ORB](orb_keypoints.PNG) |

### Feature Matching (`feature_matching.py`)

Ratio filtering reduced 8,324 raw SIFT matches to 126 candidate matches between satellite images.

| Raw matches | Ratio-filtered matches |
| --- | --- |
| ![Raw](raw_matches.PNG) | ![Filtered](filtered_matches.PNG) |

### Homography (`homography.py`)

Spatial keypoint filtering increased the RANSAC inlier ratio from 20.6% to 33.3% for the tested image pair.

| Without spatial filtering | With spatial filtering |
| --- | --- |
| ![Pipeline A](homography_a.PNG) | ![Pipeline B](homography_b.PNG) |

### Image Stitching (`image_stitching.py`)

Comparison of blending methods on overlapping photographs. Linear feathering produced a smoother transition across the overlap.

| Simple averaging | Linear feathering |
| --- | --- |
| ![Averaging](averaging.PNG) | ![Feathering](feathering.PNG) |

*Results shown are from the original experiments. The portfolio scripts have since been reorganized and updated.*
