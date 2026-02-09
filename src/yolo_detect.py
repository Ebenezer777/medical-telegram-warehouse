import os
import pandas as pd
from ultralytics import YOLO

model = YOLO('yolov8n.pt')

def run_detection():
    image_dir = 'data/raw/images/'
    results_list = []

    for channel in os.listdir(image_dir):
        channel_path = os.path.join(image_dir, channel)
        for img_file in os.listdir(channel_path):
            img_path = os.path.join(channel_path, img_file)
            results = model(img_path)
            
            for r in results:
                names = r.names
                classes = r.boxes.cls.tolist()
                conf = r.boxes.conf.tolist()
                
                detected_objects = [names[int(c)] for c in classes]
                
                # Logic for classification
                category = 'other'
                if 'person' in detected_objects and ('bottle' in detected_objects or 'cup' in detected_objects):
                    category = 'promotional'
                elif 'bottle' in detected_objects or 'vase' in detected_objects:
                    category = 'product_display'
                elif 'person' in detected_objects:
                    category = 'lifestyle'

                results_list.append({
                    "message_id": img_file.split('.')[0],
                    "detected_objects": detected_objects,
                    "confidence": conf,
                    "image_category": category
                })

    df = pd.DataFrame(results_list)
    df.to_csv('data/yolo_detections.csv', index=False)

if __name__ == "__main__":
    run_detection()