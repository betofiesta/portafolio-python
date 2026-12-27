from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent


mediciones = []

with open(BASE_DIR / "mediciones.txt", "r") as archivo:
    for linea in archivo:
        dato = linea.strip()

        if dato == "":
            continue

        medicion = float(dato)
        mediciones.append(medicion)

if len(mediciones) == 0:
    print("Error: no hay mediciones para analizar.")
    exit()

media = sum(mediciones) / len(mediciones)
minimo = min(mediciones)
maximo = max(mediciones)

print("Media:", media)
print("Mínimo:", minimo)
print("Máximo:", maximo)

with open(BASE_DIR / "informe.txt", "w") as archivo:
    archivo.write("INFORME DE MEDICIONES\n")
    archivo.write("====================\n")
    archivo.write(f"Cantidad: {len(mediciones)}\n")
    archivo.write(f"Media: {media}\n")
    archivo.write(f"Mínimo: {minimo}\n")
    archivo.write(f"Máximo: {maximo}\n")