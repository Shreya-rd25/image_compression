import numpy as np
import matplotlib.pyplot as plt
from PIL import Image
from svd_utilis import compress_color_image

# ---------------------------
# LOAD IMAGE
# ---------------------------

img = Image.open("image.jpg")
img = img.resize((400,400))

image_matrix = np.array(img)

print("Image Shape:", image_matrix.shape)

# ---------------------------
# COMPRESS IMAGE
# ---------------------------

k_values = [10,30,60,100]

plt.figure(figsize=(10,8))

for i,k in enumerate(k_values):

    compressed, S = compress_color_image(image_matrix,k)

    plt.subplot(2,2,i+1)
    plt.imshow(compressed)
    plt.title(f"k={k}")
    plt.axis("off")

plt.suptitle("SVD Image Compression")

plt.show()


# ---------------------------
# SINGULAR VALUE DECAY
# ---------------------------

plt.figure()

plt.plot(S)

plt.title("Singular Value Decay")
plt.xlabel("Index")
plt.ylabel("Singular Value")

plt.show()


# ---------------------------
# PSNR CALCULATION
# ---------------------------

def PSNR(original, compressed):

    mse = np.mean((original-compressed)**2)

    if mse == 0:
        return 100

    max_pixel = 255.0

    psnr = 20 * np.log10(max_pixel/np.sqrt(mse))

    return psnr


print("\nPSNR VALUES")

for k in k_values:

    compressed,_ = compress_color_image(image_matrix,k)

    value = PSNR(image_matrix,compressed)

    print("k =",k,"PSNR =",value)