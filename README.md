# Extract loop from video file
## Installation
`pip install -r requirements.txt`

## Finding loop
1. Clean data/frames
2. Put your video into data
3. Find video framerate `ffmpeg -i data/video.mp4`<br />
Look for something like `Stream #0:0: Video: h264 ... 1920x1080, 30 fps`
4. `ffmpeg -i data/video.mp4 data/frames/frame_%06d.png`
5. Find number of frame you want to start from
6. Decide minimal loop end
7. Run `python .\script.py #frameRate #firstFrame #minimalLoopEnd`<br />
Example: `python .\script.py #frameRate 346 100`
8. Run command outputted by the script<br />
Example: `ffmpeg -i data/video.mp4 -ss 5.77 -to 13.77 -c:v libx264 -crf 18 -preset veryfast -c:a copy data/loop_cycle.mp4`