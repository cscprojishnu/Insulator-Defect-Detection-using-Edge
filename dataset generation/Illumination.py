pip install opencv-python numpy


import cv2
import os

def low_light(image, alpha=0.4, beta=-30):
    return cv2.convertScaleAbs(image, alpha=alpha, beta=beta)

input_folder = r""
output_folder = r""

os.makedirs(output_folder, exist_ok=True)


for filename in os.listdir(input_folder):
    if filename.lower().endswith(('.png', '.jpg', '.jpeg', '.bmp')):
        
        img_path = os.path.join(input_folder, filename)
        img = cv2.imread(img_path)

        if img is None:
            continue

        dark = low_light(img, alpha=0.4, beta=-20)

        fb = "b_" + filename
        save_path = os.path.join(output_folder, fb)
        cv2.imwrite(save_path, dark)

print("All images processed and saved!")