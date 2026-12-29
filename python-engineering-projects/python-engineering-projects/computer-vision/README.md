# Computer Vision and Image Processing

Four Python/OpenCV labs exploring feature extraction, correspondence filtering, planar registration and image blending.

| Script | Lab | Purpose |
| --- | --- | --- |
| `feature_detection.py` | 7 | SIFT and ORB keypoints, descriptors and descriptor plot |
| `feature_matching.py` | 8 | Brute-force/FLANN matching, distance and ratio filters, symmetry comparison |
| `homography.py` | 9 | Compare RANSAC homographies with and without spatial keypoint filtering |
| `image_stitching.py` | 10 | Warp image pairs and compare simple averaging with linear feathering |

## Run

Use Python 3 with OpenCV, NumPy and Matplotlib. From this folder:

```bash
python -m pip install -r requirements.txt
python feature_detection.py
python feature_matching.py
python homography.py
python image_stitching.py
```

Add the required input files to [data/](data/) first; see the filename list there. Outputs are written to `results/`. In `feature_matching.py`, set `DETECTOR` to SIFT or ORB to run each comparison. Visualization images show up to 100 of the filtered matches, while printed candidate counts report the complete set.

The spatial filter ranges in the homography script are specific to the original lab image pair. Update them if you use a different pair. The image-stitching lab uses a simplified canvas and assumes an appropriate overlapping image pair; complex camera motion, negative translations and non-planar scenes may require changes to the original method.

## Reported results

The Lab 8 report recorded 8,324 raw SIFT brute-force matches and 126 ratio-filtered candidates on the pre/post-disaster image pair. This does not establish that all remaining matches were correct. Lab 10 separately used ordinary overlapping photos, rather than the satellite dataset.

The final plots and images from the original run were not provided with the scripts. Add your own approved sample images or rerun the scripts with inputs that you are permitted to distribute.
