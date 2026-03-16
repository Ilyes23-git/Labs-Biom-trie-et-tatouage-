import os
import matplotlib.pyplot as plt
import numpy as np
from skimage.metrics import structural_similarity as compare_ssim
from PIL import Image, ImageEnhance, ImageFilter, ImageOps



def preprocess(image_path):
    T = 128
    image = Image.open(image_path)
    image_gris = image.convert("L")
    image_dimensionnée = image_gris.resize((300,300))
    image_egal = ImageOps.equalize(image_dimensionnée)
    image_binarisée = image_egal.point(lambda p: 255 if p > T else 0)
    image_final = image_binarisée.filter(ImageFilter.FIND_EDGES)

    result = np.array(image_final)

    return result

img1 = preprocess()
img2 = preprocess()
similarity = compare_ssim(img1, img2, data_range=255)

if similarity >= 0.75:
    print('Accepté')
else:
    print('Rejetée')

