from tkinter import filedialog, messagebox
import rasterio
from src.data_service import set_layer

def load_data_and_remember_outcome():
    layer = load_data()
    set_layer(layer)
    return True

def load_data():
    path = filedialog.askopenfilename(
        title="Wybierz warstwę rastrową",
        filetypes=[
            ("Pliki rastrowe", "*.tif *.tiff *.img *.asc *.png *.jpg"),
            ("GeoTIFF", "*.tif *.tiff"),
            ("Wszystkie pliki", "*.*"),
        ],
    )
    if not path:
        return None
    try:
        layer = rasterio.open(path)
    except Exception:
        messagebox.showwarning(
            "Błąd wczytywania",
            "Nie udało się wczytać wybranego pliku.\n"
            "Upewnij się, że jest to prawidłowy plik rastrowy GIS.",
        )
        return None
    return layer