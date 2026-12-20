# Invisibility Cloak

Hold up a green cloth in front of the camera and it disappears.
Built with Python and OpenCV using my laptop's webcam.

## How it works
- Each camera frame is converted to HSV, which separates color from
  brightness, so the cloth is easier to find under different lighting.
- Everything that matches the cloth's green becomes a mask.
- Sliders let me tune the color range live until only the cloth shows up.
- The cloth area gets replaced with a saved picture of the empty background,
  so it looks see-through.

## Run it
```bash
pip install opencv-python numpy
python main.py
```
Press `b` with nobody in the frame to save the background, then step in
with a green cloth. Press `q` to quit.

## Next
Moving it to an ESP32-CAM on a servo that scans the whole room, so the
cloak keeps working while the camera turns.
