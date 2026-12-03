import tkinter as tk
from tkinter import messagebox
import rasterio
from rasterio.warp import calculate_default_transform, reproject, Resampling
from rasterio.io import MemoryFile

from src.data_service import get_layer, set_layer

def coordinate_system():
    layer = get_layer()

    if layer is None:
        return

    if layer.crs is None:
        current_crs = "Brak zdefiniowanego układu"
    else:
        epsg = layer.crs.to_epsg()
        current_crs = f"EPSG:{epsg}" if epsg else str(layer.crs)

    window = tk.Toplevel()
    window.title("Zmień układ współrzędnych")
    window.geometry("400x300")

    tk.Label(window, text=f"Obecny układ: {current_crs}").pack(pady=5)

    new_crs_var = tk.StringVar()

    tk.Label(window, text="Cyfry nowego układu współrzędnych:").pack(pady=5)
    tk.Entry(window, textvariable=new_crs_var).pack(pady=5)

    def apply_crs():
        code = new_crs_var.get().strip()
        if not code:
            return
        try:
            dst_crs = f"EPSG:{code}"

            transform, width, height = calculate_default_transform(
                layer.crs, dst_crs, layer.width, layer.height, *layer.bounds
            )

            kwargs = layer.meta.copy()
            kwargs.update({
                "crs": dst_crs,
                "transform": transform,
                "width": width,
                "height": height
            })

            memfile = MemoryFile()
            dst = memfile.open(**kwargs)

            for i in range(1, layer.count + 1):
                reproject(
                    source=rasterio.band(layer, i),
                    destination=rasterio.band(dst, i),
                    src_transform=layer.transform,
                    src_crs=layer.crs,
                    dst_transform=transform,
                    dst_crs=dst_crs,
                    resampling=Resampling.nearest
                )

            set_layer(dst)
            window.destroy()

        except Exception as e:
            messagebox.showerror("Błąd", f"Nie udało się zmienić układu:\n{e}")

    tk.Button(
        window,
        text="Zmień",
        command=apply_crs
    ).pack(pady=10)