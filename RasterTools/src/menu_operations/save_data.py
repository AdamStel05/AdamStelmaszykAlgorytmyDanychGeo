from tkinter import filedialog, messagebox
import rasterio
from src.data_service import get_layer

def save_data():
    layer = get_layer()
    if layer is None:
        return
    path = filedialog.asksaveasfilename(
        title="Zapisz warstwę rastrową",
        defaultextension=".tif",
        filetypes=[
            ("GeoTIFF", "*.tif"),
            ("ERDAS Imagine", "*.img"),
            ("ASCII Grid", "*.asc"),
        ],
    )
    if not path:
        return
    try:
        profile = layer.profile.copy()
        if path.lower().endswith((".tif", ".tiff")):
            profile.update(driver="GTiff")

        data = layer.read()
        with rasterio.open(path, "w", **profile) as dst:
            dst.write(data)

        messagebox.showinfo("Zapisano plik", "Warstwę rastrową zapisano poprawnie.")
    except Exception:
        messagebox.showwarning(
            "Błąd zapisu", "Nie udało się zapisać warstwy rastrowej."
	)