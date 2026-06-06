import time
import numpy as np
import cv2
from ultralytics import YOLO

# Load model
model = YOLO("../road_accident_detection/models/yolov8n.pt")

# Create a dummy frame (640x360)
frame = np.random.randint(0, 255, (360, 640, 3), dtype=np.uint8)

# Warmup
print("Warming up...")
for _ in range(5):
    _ = model(frame, verbose=False)

# Benchmark imgsz=640
print("Benchmarking imgsz=640...")
start = time.time()
for _ in range(20):
    _ = model(frame, verbose=False, imgsz=640)
duration_640 = time.time() - start
fps_640 = 20 / duration_640
print(f"imgsz=640: {fps_640:.2f} FPS ({duration_640/20*1000:.1f} ms/frame)")

# Benchmark imgsz=480
print("Benchmarking imgsz=480...")
start = time.time()
for _ in range(20):
    _ = model(frame, verbose=False, imgsz=480)
duration_480 = time.time() - start
fps_480 = 20 / duration_480
print(f"imgsz=480: {fps_480:.2f} FPS ({duration_480/20*1000:.1f} ms/frame)")

# Benchmark imgsz=320
print("Benchmarking imgsz=320...")
start = time.time()
for _ in range(20):
    _ = model(frame, verbose=False, imgsz=320)
duration_320 = time.time() - start
fps_320 = 20 / duration_320
print(f"imgsz=320: {fps_320:.2f} FPS ({duration_320/20*1000:.1f} ms/frame)")
