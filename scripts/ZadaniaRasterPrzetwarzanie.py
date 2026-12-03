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

# Zadania b

max_elev = np.max(dem)
row, col = np.unravel_index(np.argmax(dem), dem.shape)
x, y = src.xy(row, col)
print(x)
print(y)