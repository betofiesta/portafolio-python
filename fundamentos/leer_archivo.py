numeros=[]
#scrip para habrir archivos
with open("datos.txt", "r") as archivo:
    for linea in archivo:
        dato = linea.strip()
        
        #si tu archivo tiene linea en 
        #blanco usamos este if
        if dato == "":
            continue
        #vamos añadir a una lista
        
        dato=int(dato)
        numeros.append(dato)

print(numeros)