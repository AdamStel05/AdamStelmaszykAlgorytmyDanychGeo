import numpy as np
import rasterio
import matplotlib.pyplot as plt

dem_data = dem.filled(np.nan)
dem_median = dem.median
dy, dx = np.gradient(dem_data, yres, xres)

window_map = np.zeros(dem_median.shape, dtype=np.uint8)
window_map[dem_median < 10] = 45
window_map[(dem_median >= 10) & (dem_median < 25)] = 30
window_map[dem_median >= 25] = 15

dem_15 = median_filter(dem_data, size=15)
dem_30 = median_filter(dem_data, size=30)
dem_45 = median_filter(dem_data, size=45)

dem_smoothed = dem_15.copy()
dem_smoothed[window_map == 30] = dem_30[window_map == 30]
dem_smoothed[window_map == 45] = dem_45[window_map == 45]

dem_smoothed = np.ma.array(
    dem_smoothed,
    mask=np.ma.getmaskarray(dem)
)