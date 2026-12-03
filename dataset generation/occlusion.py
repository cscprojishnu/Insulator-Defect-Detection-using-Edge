pip install opencv-python numpy


import cv2
import os
import random

def random_occlusion(image, num_patches=5, max_size=50):
    h, w, _ = image.shape
    occluded = image.copy()

    for _ in range(num_patches):
        patch_w = random.randint(20, min(max_size, w))
        patch_h = random.randint(20, min(max_size, h))

        x = random.randint(0, w - patch_w)
        y = random.randint(0, h - patch_h)

        occluded[y:y+patch_h, x:x+patch_w] = 0

    return occluded

input_folder = r""
output_folder = r""

os.makedirs(output_folder, exist_ok=True)

for filename in os.listdir(input_folder):
    if filename.lower().endswith(('.png', '.jpg', '.jpeg', '.bmp')):
        
        img_path = os.path.join(input_folder, filename)
        img = cv2.imread(img_path)

        if img is None:
            continue

        output = random_occlusion(img, num_patches=8, max_size=80)

        save_path = os.path.join(output_folder, filename)
        cv2.imwrite(save_path, output)

print("All images processed and saved!")