import os
import shutil
from datetime import datetime
from pathlib import Path

# Detectar carpeta del usuario
home = Path.home()

descargas = home / "Downloads"
documentos = home / "Documents"

# Elegir destino
if descargas.exists():
    base_path = descargas / "pipeline_datos"
else:
    base_path = documentos / "pipeline_datos"

# Rutas internas
data_raw = base_path / "data" / "raw"
logs_path = base_path / "logs"

# Crear carpetas
os.makedirs(data_raw, exist_ok=True)
os.makedirs(logs_path, exist_ok=True)

# Archivo origen (el CSV que tienes en tu proyecto actual)
origen = "ventas.csv"

# Nombre con fecha
fecha = datetime.now().strftime("%d-%m-%Y_%H-%M")
archivo_destino = data_raw / f"ventas_{fecha}.csv"

try:
    shutil.copy(origen, archivo_destino)
    print(f"Ingesta realizada en: {archivo_destino}")

    with open(logs_path / "ingest.log", "a") as log:
        log.write(f"{fecha} - Ingesta exitosa\n")

except Exception as e:
    print("Error en la ingesta:", e)

    with open(logs_path / "ingest.log", "a") as log:
        log.write(f"{fecha} - Error: {e}\n")