pip install opencv-python numpy


import cv2
import numpy as np
import os

input_folder = r""
output_folder = r""

os.makedirs(output_folder, exist_ok=True)

kernel_size = 15
kernel = np.zeros((kernel_size, kernel_size))
kernel[(kernel_size - 1)//2, :] = np.ones(kernel_size)
kernel = kernel / kernel_size

for filename in os.listdir(input_folder):
    if filename.lower().endswith(('.png', '.jpg', '.jpeg', '.bmp')):
        
        img_path = os.path.join(input_folder, filename)
        image = cv2.imread(img_path)

        if image is None:
            continue

        motion_blur = cv2.filter2D(image, -1, kernel)

        save_path = os.path.join(output_folder, filename)
        cv2.imwrite(save_path, motion_blur)

print("All images processed and saved!")