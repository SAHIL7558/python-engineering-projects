# Python Engineering Projects

Selected programming and hardware labs from York University's ESSE 2220 course, completed as part of my BEng in Space Engineering. The projects use Python for embedded-system interfaces, sensor data collection and computer vision.

## Projects

| Project | Tools | What it demonstrates |
| --- | --- | --- |
| [Embedded systems](embedded-systems/) | Raspberry Pi, GPIO, Python | Ultrasonic ranging and time-stamped logging, switch debouncing, joystick inputs and LED displays |
| [Computer vision](computer-vision/) | Python, OpenCV, NumPy, Matplotlib | Feature detection and matching, homography estimation and image stitching |

## Selected coursework findings

- In the button-response experiment, the team found 100 ms to be the most reliable debounce interval for the tested circuit.
- In the satellite-image matching exercise, the reported SIFT brute-force match count went from 8,324 to 126 candidate correspondences after ratio filtering. This is a candidate count, not a verified accuracy measure.
- The image-stitching lab compared simple averaging and linear feathering to address visible overlap seams.

## Getting started

Read each project's README for dependencies, input files and run instructions. The embedded scripts require a compatible Raspberry Pi and the original lab hardware. The computer-vision input images are not included.

## Background and attribution

These are academic exercises, not production systems. Some scripts adapt instructor-provided or Freenove starter code; original source credits are retained where present. The scripts were exported from coursework notebooks and prepared for this portfolio with AI-assisted path, documentation and execution fixes (see [portfolio preparation notes](PORTFOLIO_PREPARATION.md)).

**Sahil Mehta** | BEng Space Engineering, York University
