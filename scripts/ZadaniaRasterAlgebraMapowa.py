import numpy as np
import rasterio
import matplotlib.pyplot as plt
from matplotlib.colors import ListedColormap

# Zadanie a

with rasterio.open("sentinel-2-l2a_2026-08-16_S2C_MSIL2A_20260816T094031_R036_T34UDV_20260816T133909_B04.tif") as src:
    red = src.read(1)
with rasterio.open("sentinel-2-l2a_2026-08-16_S2C_MSIL2A_20260816T094031_R036_T34UDV_20260816T133909_B08.tif") as src:
    nir = src.read(1).astype(float)
ndvi = (nir - red) / (nir + red)
conditions = [
    ndvi < 0,
    (ndvi >= 0) & (ndvi < 0.2),
    (ndvi >= 0.2) & (ndvi < 0.5),
    ndvi >= 0.5
]
classes = [1, 2, 3, 4]
classification2 = np.select(conditions, classes)
unique2 = np.unique(classification2)
cmap2 = ListedColormap(plt.cm.RdYlGn(np.linspace(0, 1, len(unique2))))
plt.imshow(classification2, cmap=cmap2)
plt.colorbar(ticks=unique2)
plt.axis("off")
plt.show()

# Zadanie b

with rasterio.open("DEM_kotlina_klodzka.tif") as src:
    Klodzko = src.read(1)