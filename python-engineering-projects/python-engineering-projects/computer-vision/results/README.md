## Results

### Feature Detection (`feature_detection.py`)

Comparison of keypoints detected using SIFT and ORB.

| SIFT | ORB |
| --- | --- |
| ![SIFT keypoints](sift_keypoints.PNG) | ![ORB](results/orb_keypoints.png) |

### Feature Matching (`feature_matching.py`)

Ratio filtering reduced 8,324 raw SIFT matches to 126 candidate matches between satellite images.

| Raw matches | Ratio-filtered matches |
| --- | --- |
| ![Raw](results/raw_matches.png) | ![Filtered](results/filtered_matches.png) |

### Homography (`homography.py`)

Spatial keypoint filtering increased the RANSAC inlier ratio from 20.6% to 33.3% for the tested image pair.

| Without spatial filtering | With spatial filtering |
| --- | --- |
| ![Pipeline A](results/homography_a.png) | ![Pipeline B](results/homography_b.png) |

### Image Stitching (`image_stitching.py`)

Comparison of blending methods on overlapping photographs. Linear feathering produced a smoother transition across the overlap.

| Simple averaging | Linear feathering |
| --- | --- |
| ![Averaging](results/averaging.png) | ![Feathering](results/feathering.png) |

*Results shown are from the original experiments. The portfolio scripts have since been reorganized and updated.*
