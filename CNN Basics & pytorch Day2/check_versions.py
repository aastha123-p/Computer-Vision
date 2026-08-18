import torch
import cv2
print("Pytorch version: ",
torch.__version__)
print("OpenCV version: ",
cv2.__version__)
print("CUDA available: ",
torch.cuda.is_available())

if torch.cuda.is_available():
    print("GPU: ",
torch.cuda.get_device_name(0))