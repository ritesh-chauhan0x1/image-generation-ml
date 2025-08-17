# Image Generation ML Example
from PIL import Image
import numpy as np

array = np.random.rand(100,100,3) * 255
img = Image.fromarray(array.astype('uint8')).convert('RGB')
img.save('random_image.png')
