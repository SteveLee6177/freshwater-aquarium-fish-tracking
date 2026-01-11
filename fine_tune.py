from ultralytics import YOLO
# Load original model architecture 
model = YOLO("yolov8n.pt")  
# Train the model using custom dataset
model.train(data="Fish-detection-2/data.yaml", epochs=20, imgsz=640)

# Save predict on a single image. (Results in runs/detect/train2)
results = model.predict(source="images\\picture32.jpg", save=True)