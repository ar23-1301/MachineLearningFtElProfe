import numpy as np
import pandas as pd

# Ejercicio 1: Crear un DataFrame
data = {
    "Nombre": ["Ana", "Luis", "Marta", "Pedro"],
    "Edad": [23, 30, 25, 27],
    "Ciudad": ["Madrid", "Barcelona", "Valencia", "Sevilla"],
    "Puntaje": [85, 90, 78, 92]
}
df = pd.DataFrame(data)

print("Ejercicio 1: DataFrame original")
print(df)
print()

# Ejercicio 2: Filtrar datos (edad > 25)
mayores_25 = df[df["Edad"] > 25]

print("Ejercicio 2: Edad mayor a 25")
print(mayores_25)
print()

# Ejercicio 3: Estadísticas básicas
edad_media = df["Edad"].mean()
edad_max = df["Edad"].max()
edad_min = df["Edad"].min()
puntaje_medio = df["Puntaje"].mean()

print("Ejercicio 3: Estadísticas básicas")
print(f"Edad media: {edad_media}")
print(f"Edad máxima: {edad_max}")
print(f"Edad mínima: {edad_min}")
print(f"Puntaje medio: {puntaje_medio}")
print()

# Ejercicio 4: Nueva columna "Aprobado"
df["Aprobado"] = np.where(df["Puntaje"] >= 80, "Sí", "No")

print("Ejercicio 4: DataFrame con columna Aprobado")
print(df)