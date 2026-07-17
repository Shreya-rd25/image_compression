import numpy as np

# SVD compression for one channel
def svd_compress(channel, k):

    U, S, Vt = np.linalg.svd(channel, full_matrices=False)

    Uk = U[:, :k]
    Sk = np.diag(S[:k])
    Vk = Vt[:k, :]

    compressed = Uk @ Sk @ Vk

    return compressed, S


# Compress color image
def compress_color_image(image, k):

    R = image[:, :, 0]
    G = image[:, :, 1]
    B = image[:, :, 2]

    R_comp, Sr = svd_compress(R, k)
    G_comp, Sg = svd_compress(G, k)
    B_comp, Sb = svd_compress(B, k)

    compressed = np.stack((R_comp, G_comp, B_comp), axis=2)

    compressed = np.clip(compressed, 0, 255)

    return compressed.astype('uint8'), Sr