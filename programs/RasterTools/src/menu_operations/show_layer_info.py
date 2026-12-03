from tkinter import messagebox
from src.data_service import get_layer

def show_layer_info():
    layer = get_layer()
    if layer is None:
        return
    info = (
        f"Wymiary (szer. x wys.): {layer.width} x {layer.height} px\n"
        f"Liczba kanałów (pasm): {layer.count}\n"
        f"Typ danych: {', '.join(layer.dtypes)}\n"
        f"Układ współrzędnych: {layer.crs}"
    )
    messagebox.showinfo("Informacje o warstwie rastrowej", info)