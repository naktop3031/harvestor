import uuid   # Unique identifier
import os
import time
import torch
from matplotlib import pyplot as plt
import cv2

model = torch.hub.load('ultralytics/yolov5', 'custom', path='yolov5/runs/train/exp11/weights/last.pt', force_reload=True)