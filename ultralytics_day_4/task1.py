#downloading the model 
from ultralytics import YOLO
model = YOLO("yolov8n.pt")  # load a pretrained model (recommended for training)    
results = model.predict(source="bangkok-city-road-traffic-timelapse-cars-moving-urban-street-scene-thailand-street-vehicles-driving-447957847.webp", conf=0.5, save=True, save_txt=True)  # predict on an image