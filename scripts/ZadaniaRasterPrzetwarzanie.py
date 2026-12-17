import rasterio
import numpy as np
import matplotlib.pyplot as plt
from rasterio.plot import show
import random
from PIL import Image
import os
import sys
proj_path = os.path.join(sys.prefix, "Lib", "site-packages", "rasterio", "proj_data")
os.environ["PROJ_LIB"] = proj_path
os.environ["PROJ_DATA"] = proj_path
from rasterio.transform import from_bounds

with rasterio.open("DEM_kotlina_klodzka.tif") as src:
    dem = src.read(1, masked=True)

# Zadanie a

jeden = np.random.choice(dem.compressed(), size=3, replace=False)
dwa = np.random.choice(dem.compressed(), size=30, replace=False)
trzy = np.random.choice(dem.compressed(), size=300, replace=False)
cztery = np.random.choice(dem.compressed(), size=3000, replace=False)
print(np.mean(jeden))
print(np.mean(dwa))
print(np.mean(trzy))
print(np.mean(cztery))
print(np.mean(dem.compressed()))

# Zadanie b

max_elev = np.max(dem)
row, col = np.unravel_index(np.argmax(dem), dem.shape)
x, y = src.xy(row, col)
print(x)
print(y)

# Zadanie c

rows, cols = np.ma.where(dem > 1000)
min_row, max_row = np.min(rows), np.max(rows)
print(min_row, max_row)
min_col, max_col = np.min(cols), np.max(cols)
print(min_col, max_col)
min_x, max_y = src.xy(min_row, min_col)
print(min_x, max_y)
max_x, min_y = src.xy(max_row, max_col)
print(max_x, min_y)

# Zadanie d

with rasterio.open("Zrzut_ekranu_siatki.png") as src:
    image = src.read()
    image = image[:3]
    height = src.height
    width = src.width
    left = 21 + 37/60
    bottom = 53 + 26/60
    right = 23 + 18/60
    top = 54
    transform = from_bounds(
        left,
        bottom,
        right,
        top,
        width,
        height
    )
    print(transform.a)
    print(transform.b)
    print(transform.c)
    print(transform.d)
    print(transform.e)
    print(transform.f)
with rasterio.open(
    "siatka_georef.tif",
    "w",
    driver="GTiff",
    height=height,
    width=width,
    count=3,
    dtype=image.dtype,
    crs="EPSG:4326",
    transform=transform
) as dst:
    dst.write(image)