numeros =[]

with open("../datos.txt", "r") as archivo:
    for linea in archivo:
        dato = linea.strip()
        
        if dato == "":
            continue
        
        numeros.append(int(dato))

suma = sum(numeros)
cantidad=len(numeros)
media=suma/cantidad

with open("resultados.txt", "w") as archivo:
    archivo.write(f"Suma: {suma}\n")
    archivo.write(f"Cantidad: {cantidad}\n")
    archivo.write(f"Media: {media}\n")