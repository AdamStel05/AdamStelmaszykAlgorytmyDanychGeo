import rasterio
import numpy as np
import matplotlib.pyplot as plt
from rasterio.plot import show
import random

with rasterio.open("DEM_kotlina_klodzka.tif") as src:
    dem0 = src.read()
fig, ax = plt.subplots()
show(dem0, ax=ax)

with rasterio.open("DEM_kotlina_klodzka.tif") as src:
    dem = src.read(masked=True)

print(mean(random.randint(3600), random.randint(2400)) for v in (0, 3))
print(mean(random.randint(3600), random.randint(2400)) for v in (0, 30))
print(mean(random.randint(3600), random.randint(2400)) for v in (0, 300))
print(mean(random.randint(3600), random.randint(2400)) for v in (0, 3000))