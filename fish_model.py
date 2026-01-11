from ultralytics import YOLO
import cv2
from deep_sort_realtime.deepsort_tracker import DeepSort
import numpy as np
from collections import defaultdict
from mongo import insert_fish_single
from datetime import datetime

def load_models():
    model = YOLO("runs\\detect\\train\\weights\\best.pt")

    tracker = DeepSort(
        max_age=3,
        n_init=3,
        max_iou_distance=0.7,
    )

    track_history = defaultdict(lambda: [])
    return model, tracker, track_history

#video_path = "resized_output_video.mp4"
video_path = "output_video2.mp4"


#cap = cv2.VideoCapture(video_path)
"""
while cap.isOpened():
    success, frame = cap.read()
    if not success:
        break
"""
        
def process_frame(frame, model, tracker, frame_count, client):
    # Run prediction on single frame
    results = model(frame, conf=0.25, verbose=False)

    detections = []
    for result in results[0].boxes.data.tolist():
        x1, y1, x2, y2, conf, cls = result
        #print(f"Detection: {x1}, {y1}, {x2}, {y2}, {conf}, {cls}")
        bbox = np.array([x1, y1, x2-x1, y2-y1]) # x, y, width, height of bbox
        detections.append((bbox, conf, 'fish'))

    tracks = tracker.update_tracks(detections, frame=frame)
    

    for track in tracks:
        if not track.is_confirmed():
            continue
        track_id = track.track_id
        bbox = track.to_tlwh()
        x1, y1, w, h = bbox
        x2, y2 = int(x1 + w), int(y1 + h)
        confidence = track.get_det_conf()
        #print(f"Track ID: {track_id}, BBox: {bbox}, Confidence: {confidence}")
        
        # Draw bounding box and track ID on the frame
        if confidence is not None:
            cv2.rectangle(frame, (int(x1), int(y1)), (int(x2), int(y2)), (0, 255, 0), 2)
            cv2.putText(frame, f"ID: {track_id}", (int(x1), int(y1) - 10), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 255, 0), 2)
            cv2.putText(frame, f"Conf: {confidence:.2f}", (int(x1), int(y1) - 25), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 255, 0), 2)

            current_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S.%f")[:-3]

            json_object = {
                "fish_id": track_id,
                "confidence": confidence,
                "frame": frame_count,
                "timestamp": current_time,
                "fish_bbox": {
                    "x1": int(x1),
                    "y1": int(y1),
                    "x2": int(x2),
                    "y2": int(y2),
                }
            }

            #Save to MongoDB
            insert_fish_single(client, json_object, "fishes", "live_fish")

            
    
    # Visualize results on the frame
    # Display the annotated frame
    return frame
    
        
