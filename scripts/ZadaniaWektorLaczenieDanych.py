import geopandas as gpd
import matplotlib.pyplot as plt

# Zadanie a

continents = gpd.read_file("pg3.geojson")
countries = gpd.read_file("pg2.geojson")
two_continents = countries.geometry.crosses(continents.geometry.iloc[0])
print(two_continents)

# Zadanie b

lakes = gpd.read_file("hj1.geojson")
ChinyMongolia = countries[countries["nazwa"] == "Chiny", "Mongolia"]

# Zadanie c

