import os
import shutil

ruta_carpeta = 'C:\\Users\\gerar\\Downloads\\testing'
for nombre in os.listdir(ruta_carpeta):
    ruta_completa = os.path.join(ruta_carpeta, nombre)
    
    if os.path.isfile(ruta_completa):
        nombre, extension = os.path.splitext(nombre)
        print(f"(A) Archivo: {ruta_completa}\nNombre: {nombre}\nExtension: {extension}\n")

        carpeta_destino = os.path.join(ruta_carpeta, extension[1:])  # Eliminar el punto de la extensión
        if not os.path.exists(carpeta_destino):
            os.makedirs(carpeta_destino)

        shutil.move(ruta_completa, carpeta_destino)
        print("Archivo movido a la carpeta correspondiente.\n")
        
    elif os.path.isdir(ruta_completa):
        print(f"(C) Carpeta: {nombre}")