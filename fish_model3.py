from ultralytics import YOLO
import cv2
from deep_sort_realtime.deepsort_tracker import DeepSort
import numpy as np
from mongo import connect_mongo, insert_fish
import time

model = YOLO("runs\\detect\\train\\weights\\best.pt", verbose=False)

tracker = DeepSort(
    max_age=3,
    n_init=3,
    max_iou_distance=0.7,
)


#video_path = "resized_output_video.mp4"
video_path = "output_video2.mp4"

cap = cv2.VideoCapture(video_path)
original_fps = round(cap.get(cv2.CAP_PROP_FPS))

frame_count = 0
database_list = []

start_time = time.time()

while cap.isOpened():
    success, frame = cap.read()
    if not success:
        print("End of video or error reading the video.")
        break


    # Run prediction on single frame
    results = model(frame, conf=0.25, verbose=False)

    detections = []
    for result in results[0].boxes.data.tolist():
        x1, y1, x2, y2, conf, cls = result
        #print(f"Detection: {x1}, {y1}, {x2}, {y2}, {conf}, {cls}")
        bbox = np.array([x1, y1, x2-x1, y2-y1]) # x, y, width, height of bbox
        detections.append((bbox, conf, 'fish'))

    tracks = tracker.update_tracks(detections, frame=frame)
    

    #For each track, save all the values and store it in the database.
    for track in tracks:
        if not track.is_confirmed():
            continue
        track_id = track.track_id
        bbox = track.to_tlwh()
        x1, y1, w, h = bbox
        x2, y2 = int(x1 + w), int(y1 + h)
        confidence = track.get_det_conf()
        
        if confidence is not None:
            cv2.rectangle(frame, (int(x1), int(y1)), (int(x2), int(y2)), (0, 255, 0), 2)
            cv2.putText(frame, f"ID: {track_id}", (int(x1), int(y1) - 10), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 255, 0), 2)
            cv2.putText(frame, f"Conf: {confidence:.2f}", (int(x1), int(y1) - 25), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 255, 0), 2)

            # Save trackid, confidence, frame, bbox to json object
            #timestamp = round(time.time() - start_time, 5)
            json_object = {
                "video_name": video_path.split(".")[0],
                "fish_id": track_id,
                "confidence": confidence,
                "frame": frame_count,
                "timestamp_secs": frame_count / original_fps,
                "fish_bbox": {
                    "x1": int(x1),
                    "y1": int(y1),
                    "x2": int(x2),
                    "y2": int(y2),
                }
            }
            # Append the json object to the database list
            #database_list.append(json_object)

        # Track history for visualization

    
    # Visualize results on the frame
    # Display the annotated frame
    cv2.imshow("YOLO11 Tracking", frame)
    
    if cv2.waitKey(1) & 0xFF == ord("q"):
        #print("Database List: ", database_list)
        break
    
    frame_count += 1
    print(f"Processed frame {frame_count}")

    
cap.release
cv2.destroyAllWindows()

#Save list of json objects to mongoDB
print("Video ended. Saving to MongoDB...")
#client = connect_mongo()
#insert_fish(client, database_list)
print("End of program.")