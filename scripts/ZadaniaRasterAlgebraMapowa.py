import numpy as np
import os
import sys
proj_path = os.path.join(sys.prefix, "Lib", "site-packages", "rasterio", "proj_data")
os.environ["PROJ_LIB"] = proj_path
os.environ["PROJ_DATA"] = proj_path
import rasterio
import matplotlib.pyplot as plt
from matplotlib.colors import ListedColormap
import matplotlib.colors as mcolors
import matplotlib.patches as mpatches
from rasterio.enums import Resampling
from rasterio.warp import calculate_default_transform, reproject
from scipy.ndimage import uniform_filter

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
  transform, width, height = calculate_default_transform(
      src.crs, "EPSG:2180", src.width, src.height, *src.bounds
  )
  Klodzko = np.empty((height, width), dtype=np.float32)
  reproject(
      source=rasterio.band(src, 1),
      destination=Klodzko,
      src_transform=src.transform,
      src_crs=src.crs,
      src_nodata=src.nodata,
      dst_transform=transform,
      dst_crs="EPSG:2180",
      dst_nodata=np.nan,
      resampling=Resampling.bilinear,
  )
xres = transform.a
yres = -transform.e
dz_dy, dz_dx = np.gradient(Klodzko, xres, yres)
slope = np.degrees(np.arctan(np.sqrt(dz_dx**2 + dz_dy**2)))
progi = [5, 15, 30]
klasy = np.digitize(slope, bins=progi, right=False)
klasy = np.where(np.isnan(slope), np.nan, klasy)
kolory = ["#0000FF", "#00FF00", "#000000", "#FF0000"]
etykiety = [
    "0° – 5° (teren płaski)",
    "5° – 15° (łagodne stoki)",
    "15° – 30° (strome stoki)",
    "powyżej 30° (bardzo strome stoki)",
]
fig, axes = plt.subplots(figsize=(10, 8))
im = axes.imshow(klasy, cmap=mcolors.ListedColormap(kolory), vmin=-0.5, vmax=3.5)
legenda_elementy = [
    mpatches.Patch(color=kolory[i], label=etykiety[i]) for i in range(4)
]
axes.legend(
    handles=legenda_elementy,
    loc="upper right",
    framealpha=1,
)
plt.tight_layout()
plt.show()

# Zadanie c

step = max(1, max(Klodzko.shape) // 1500)
Klodzko_sub = Klodzko[::step, ::step]
if np.ma.isMaskedArray(Klodzko_sub):
  Klodzko_data = Klodzko_sub.filled(np.nan)
  maska = np.ma.getmaskarray(Klodzko_sub)
else:
  Klodzko_data = np.array(Klodzko_sub, dtype=float)
  maska = np.isnan(Klodzko_data)
p33, p66 = np.nanpercentile(Klodzko_data, [33, 66])
window_map = np.zeros(Klodzko_data.shape, dtype=np.uint8)
window_map[Klodzko_data < p33] = 45
window_map[(Klodzko_data >= p33) & (Klodzko_data < p66)] = 30
window_map[Klodzko_data >= p66] = 15
s15 = max(1, 15 // step)
s30 = max(1, 30 // step)
s45 = max(1, 45 // step)
fill_val = np.nanmedian(Klodzko_data)
data_clean = np.where(np.isnan(Klodzko_data), fill_val, Klodzko_data)
dem_15 = uniform_filter(data_clean, size=s15)
dem_30 = uniform_filter(data_clean, size=s30)
dem_45 = uniform_filter(data_clean, size=s45)
dem_smoothed = dem_15.copy()
dem_smoothed[window_map == 30] = dem_30[window_map == 30]
dem_smoothed[window_map == 45] = dem_45[window_map == 45]
dem_smoothed = np.ma.array(dem_smoothed, mask=maska)
fig, axes = plt.subplots(1, 2, figsize=(16, 7))
vmin = np.nanmin(Klodzko_data)
vmax = np.nanmax(Klodzko_data)
axes[0].imshow(dem_smoothed, cmap="terrain", vmin=vmin, vmax=vmax)
for ax in axes:
  ax.axis("off")
plt.tight_layout()
plt.show()