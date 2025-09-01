import cv2, os, numpy as np
import sys
import math

# Get starting frame from argument, default to 1 if not provided
framerate = int(sys.argv[1]) if len(sys.argv) > 1 else 1
start_frame = int(sys.argv[2]) if len(sys.argv) > 1 else 1
min_loop_size = int(sys.argv[3]) if len(sys.argv) > 1 else 1
frame_files = sorted(os.listdir("data/frames"))
ref_frame_name = f"frame_{start_frame:06d}.png"
ref = cv2.imread(f"data/frames/{ref_frame_name}")

best_match = None
lowest_diff = float("inf")

# Only compare frames from the starting frame onward (excluding the reference itself)
skip_count = 0
skipping = True
for f in frame_files:
    if f < ref_frame_name:
        continue
    if f == ref_frame_name:
        skipping = True
        skip_count = 0
        continue
    if skipping:
        skip_count += 1
        if skip_count < min_loop_size:
            continue
        else:
            skipping = False
    img = cv2.imread("data/frames/" + f)
    diff = np.mean(cv2.absdiff(ref, img))  # average pixel difference
    if diff < lowest_diff:
        lowest_diff = diff
        best_match = f
    if diff == 0:
        break;

best_frame = int(best_match.split('_')[1].split('.')[0])
startTime = math.ceil(start_frame / framerate * 100) / 100
endTime = math.ceil(best_frame / framerate * 100) / 100

print("Best loop frame:", best_match, "with diff", lowest_diff)
print("Please run to extract loop:")
print("ffmpeg -i data/video.mp4 -ss", startTime, "-to ", endTime," -c:v libx264 -crf 18 -preset veryfast -an -c:a copy data/loop_cycle.mp4")