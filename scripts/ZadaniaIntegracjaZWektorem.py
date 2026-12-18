import rasterio
from rasterio.merge import merge
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.colors import LinearSegmentedColormap
import os

# Zadanie a

with rasterio.open("83289_1747253_M-34-42-A-d-1-3.asc") as src:
    dem1 = src.read()
with rasterio.open("83289_1747242_M-34-42-A-c-2-4.asc") as src:
    dem2 = src.read()
with rasterio.open("83289_1747248_M-34-42-A-c-4-2.asc") as src:
    dem3 = src.read()
with rasterio.open("83289_1747257_M-34-42-A-d-3-1.asc") as src:
    dem4 = src.read()
rasters = [dem1, dem2, dem3, dem4]
mosaic, transform = merge(rasters)
print(mosaic.shape)
profile = rasters[0].profile.copy()
profile.update(
    driver="GTiff",
    height=mosaic.shape[1],
    width=mosaic.shape[2],
    transform=transform,
    crs="EPSG:2180",
    nodata=-9999
)
plt.imshow(np.ma.masked_equal(mosaic[0], -9999), cmap="terrain")
plt.colorbar(label="Wysokość [m n.p.m.]")
plt.title("Połączony NMT")
plt.axis("off")
plt.show()

# Zadanie b



# Zadanie c

