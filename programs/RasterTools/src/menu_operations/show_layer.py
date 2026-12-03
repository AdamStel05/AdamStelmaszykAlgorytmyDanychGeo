import matplotlib.pyplot as plt
from rasterio.plot import show
from src.data_service import get_layer

def show_layer():
    layer = get_layer()
    if layer is None:
        return
    fig, ax = plt.subplots()
    show(layer, ax=ax, title=layer.name)
    plt.show()