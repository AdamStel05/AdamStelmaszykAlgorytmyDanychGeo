import os
import pyproj

os.environ["PROJ_LIB"] = pyproj.datadir.get_data_dir()
os.environ["PROJ_DATA"] = pyproj.datadir.get_data_dir()

from src.create_window import create_window
from src.create_menu_option import create_menu_option
from src.update_menu import update_menu
from src.menu_operations.close_program import close_program
from src.menu_operations.load_data import load_data_and_remember_outcome
from src.menu_operations.show_layer import show_layer
from src.menu_operations.show_layer_info import show_layer_info
from src.menu_operations.save_data import save_data
from src.menu_operations.coordinate_system import coordinate_system

window, canvas = create_window()

create_menu_option(canvas, 350, "Wczytaj raster", lambda: load_data_and_remember_outcome(), lambda: update_menu(canvas))
create_menu_option(canvas, 400, "Zapisz raster", lambda: save_data())
create_menu_option(canvas, 450, "Informacje o rastrze", lambda: show_layer_info())
create_menu_option(canvas, 500, "Wyświetl raster", lambda: show_layer())
create_menu_option(canvas, 550, "Zmień układ wsp", lambda: coordinate_system())
create_menu_option(canvas, 600, "Wyjdź", lambda: close_program(window))

window.mainloop()