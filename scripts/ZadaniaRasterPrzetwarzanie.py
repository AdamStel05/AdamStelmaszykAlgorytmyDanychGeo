import rasterio
import numpy as np
import matplotlib.pyplot as plt
from rasterio.plot import show
import random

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