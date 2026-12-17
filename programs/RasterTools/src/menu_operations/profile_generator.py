import numpy as np
import rasterio
import matplotlib.pyplot as plt

profile = gpd.read_file(path_to_files)

with rasterio.open("NMT_merged.tif") as src:
    dem = src.read(1, masked=True)

def generate_elevation_profile(profile_path, dem_path, sampling_interval):

    profile = gpd.read_file(profile_path)
    line = profile.geometry.iloc[0]

    with rasterio.open(dem_path) as src:

        distances = np.arange(0, line.length, sampling_interval)
        distances = np.append(distances, line.length)

        sample_points = [
            line.interpolate(distance)
            for distance in distances
        ]

        coordinates = [(point.x, point.y) for point in sample_points]
        values = list(src.sample(coordinates, masked=True))
        elevations = [
            value[0] if not np.ma.is_masked(value[0]) else np.nan
            for value in values
        ]

    plt.figure(figsize=(12, 5))
    plt.plot(distances, elevations)

    plt.title(f"Profil wysokościowy - próbka co {sampling_interval} m.")
    plt.ylabel("Wysokość [m n.p.m.]")
    plt.grid()
    plt.show()

generate_elevation_profile(path_to_files+"/extra/profil.geojson", "NMT_merged.tif", 500)
generate_elevation_profile(path_to_files+"/extra/profil.geojson", "NMT_merged.tif", 50)
generate_elevation_profile(path_to_files+"/extra/profil.geojson", "NMT_merged.tif", 5)