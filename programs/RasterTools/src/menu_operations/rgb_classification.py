import numpy as np
import rasterio
import matplotlib.pyplot as plt

conditions = [
    (red > green) & (red > blue),
    (green > red) & (green > blue),
    (blue > red) & (blue > green)
]
classification_rgb = np.select(conditions, [0, 1, 2])

cmap = ListedColormap(["red", "green", "blue"])

plt.imshow(classification_rgb, cmap=cmap, vmin=0, vmax=3)
plt.colorbar(ticks=[1, 2, 3])
plt.axis("off")
plt.show()