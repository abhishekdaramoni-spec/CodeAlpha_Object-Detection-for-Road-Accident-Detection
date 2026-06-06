import cv2
import sys
import os

sys.path.append(r"c:\Users\Dell\OneDrive\ABHISHEK\ACCIDENT DETECTION\road_accident_detection")

from detector.yolo_detector import YoloDetector

video_path = r"c:\Users\Dell\OneDrive\ABHISHEK\ACCIDENT DETECTION\road_accident_detection\static\uploads\WhatsApp_Video_2026-06-04_at_8.29.31_PM.mp4"
cap = cv2.VideoCapture(video_path)

# Let's use 0.20 confidence threshold to find weak detections of the crash
detector = YoloDetector(conf_threshold=0.20)

frame_idx = 0
while cap.isOpened():
    ret, frame = cap.read()
    if not ret:
        break
    
    frame_resized = cv2.resize(frame, (640, 360))
    detections = detector.detect(frame_resized)
    
    # Check if there are any detections of 'person' or 'motorcycle' in the middle of the road
    # The middle of the road would be around x center (300 to 500), y center (150 to 250)
    for box, conf, class_name in detections:
        l, t, w, h = box
        cx = l + w/2
        cy = t + h/2
        if class_name in ['person', 'motorcycle'] and (250 < cx < 450) and (150 < cy < 250):
            print(f"Frame {frame_idx}: Detected {class_name} with confidence {conf:.2f} at center ({int(cx)}, {int(cy)}), box={[int(x) for x in box]}")
            
    frame_idx += 1

cap.release()
