

from ultralytics import YOLO

model = YOLO('../Yolo weights/yolov8l.pt')
results = model("Images/animals.jpg")

results[0].show()