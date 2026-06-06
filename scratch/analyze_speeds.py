import cv2
import sys
import os

sys.path.append(r"c:\Users\Dell\OneDrive\ABHISHEK\ACCIDENT DETECTION\road_accident_detection")

from detector.yolo_detector import YoloDetector
from detector.tracker import ObjectTracker
from detector.accident_logic import AccidentDetector

video_path = r"c:\Users\Dell\OneDrive\ABHISHEK\ACCIDENT DETECTION\road_accident_detection\static\uploads\WhatsApp_Video_2026-06-04_at_8.29.31_PM.mp4"
cap = cv2.VideoCapture(video_path)

detector = YoloDetector(conf_threshold=0.25)
tracker = ObjectTracker()
accident_detector = AccidentDetector()

frame_idx = 0
while cap.isOpened():
    ret, frame = cap.read()
    if not ret:
        break
        
    frame_resized = cv2.resize(frame, (640, 360))
    detections = detector.detect(frame_resized)
    active_tracks = tracker.update(detections, frame_resized)
    
    t_sim = frame_idx * 0.05
    accident_detector.update_states(active_tracks, t_sim)
    incidents = accident_detector.analyze_incidents(t_sim)
    
    if incidents:
        print(f"\n>>> Frame {frame_idx}: Incident Detected!")
        for inc in incidents:
            print(f"  Type: {inc['incident_type']}, Risk: {inc['risk_level']}, Description: {inc['description']}")
            
    frame_idx += 1

cap.release()
print(f"Scan finished. Total frames processed: {frame_idx}")
