import random
from pathlib import Path
from PIL import Image

CARPETA_SCRIPT = Path(__file__).resolve().parent
ORIGEN = CARPETA_SCRIPT.parent / "animals10" / "raw-img"
DESTINO = CARPETA_SCRIPT.parent / "animals10-split"
TAMANO = 224

random.seed(42)

for carpeta_clase in sorted(ORIGEN.iterdir()):
    imagenes = sorted(carpeta_clase.iterdir())
    random.shuffle(imagenes)
    n_train = int(len(imagenes) * 0.70)
    n_val = int(len(imagenes) * 0.15)
    reparto = {
        "train": imagenes[:n_train],
        "val": imagenes[n_train:n_train + n_val],
        "test": imagenes[n_train + n_val:],
    }
    for conjunto, rutas in reparto.items():
        salida = DESTINO / conjunto / carpeta_clase.name
        salida.mkdir(parents=True, exist_ok=True)
        for ruta in rutas:
            with Image.open(ruta) as img:
                img.convert("RGB").resize((TAMANO, TAMANO)).save(salida / f"{ruta.stem}.jpg", quality=95)
        print(conjunto, carpeta_clase.name, len(rutas))