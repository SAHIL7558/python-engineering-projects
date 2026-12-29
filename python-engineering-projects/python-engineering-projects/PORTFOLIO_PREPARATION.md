# Portfolio preparation and review

All eight scripts were exported from the original source notebooks supplied by Sahil. The original notebooks in Drive have not been modified.

Changes made to prepare this review bundle:

- Exported code cells as individual Python scripts and grouped them into the two project directories.
- Removed machine-specific Windows and Raspberry Pi output paths; substituted script-relative data, results and logs paths.
- Restored a working detector selection in the matching script (both alternatives were commented out in the notebook), chose compatible matchers for each detector, and enabled result-image exports.
- Enabled homography visualization output and added checks for missing inputs and insufficient matches.
- Corrected the image-stitching comparison to blend actual warped-image overlap instead of averaging pixels after image 1 had already replaced them; separate output arrays are used.
- Added documentation and dependency lists. Starter attribution notices remain in the source.

These corrections were AI-assisted portfolio preparation, not part of the historical lab results. Review and rerun them before presenting the modified code as an example of your work.

Validation: all eight Python files pass syntax compilation; full runtime tests were not possible here because the original input images, OpenCV installation, external ADC module and Raspberry Pi hardware were not available. The supplied notebooks' embedded metadata and output cells were not copied; no results are fabricated.

Before publishing: confirm the instructor's and starter-code licensing/sharing rules (including any attribution requirements), remove anything you are not authorized to post, add only appropriate input/output images, and verify the public repository from a signed-out browser. This package is a private review copy and has not been uploaded to GitHub.
