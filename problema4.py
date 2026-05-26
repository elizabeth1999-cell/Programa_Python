videoteca = [
    ["Interestelar", 2014, 9, "Ciencia Ficción"],
    ["Titanic", 1997, 8, "Drama"],
    ["Avengers: Endgame", 2019, 9, "Acción"],
    ["Coco", 2017, 10, "Animación"],
    ["Batman", 2022, 8, "Acción"],
    ["Joker", 2019, 9, "Drama"],
    ["Encanto", 2021, 7, "Animación"]
]

# FUNCIÓN PARA CONTAR LOS TÍTULOS

def contar_titulos(matriz, calificacion_minima, año_limite):
    
    contador = 0

    for titulo in matriz:

        año = titulo[1]
        calificacion = titulo[2]

        if calificacion >= calificacion_minima and año >= año_limite:
            contador += 1

    return contador
# DATOS INGRESADOS POR EL USUARIO

calificacion_minima = int(input("Ingrese la calificación mínima: "))
año_limite = int(input("Ingrese el año límite: "))

# LLAMADO DE LA FUNCIÓN

resultado = contar_titulos(videoteca, calificacion_minima, año_limite)

# RESULTADO FINAL

print("Cantidad de títulos que cumplen los criterios:", resultado)