import numpy as np
import pandas as pd

# Funciones del modelo
def calcular_z(T, V):
    return 0.10 * (T - 60) + 0.80 * (V - 4)

def sigmoide(z):
    return 1 / (1 + np.exp(-z))

# Datos de los 8 ensayos
datos = pd.DataFrame({
    "Ensayo": [1, 2, 3, 4, 5, 6, 7, 8],
    "T": [64, 62, 61, 60, 61, 60, 56, 65],
    "Vm": [4.50, 4.50, 4.25, 4.25, 4.00, 3.75, 4.00, 4.00],
    "Real": ["Falla", "Falla", "Falla", "Normal", "Normal", "Normal", "Normal", "Normal"]
})

# Calibración y predicciones (umbral 0.50 -> z >= 0)
datos["V_cal"] = datos["Vm"] - 0.50
datos["z_directo"] = calcular_z(datos["T"], datos["Vm"])
datos["Pred_directo"] = np.where(datos["z_directo"] >= 0, "Falla", "Normal")

datos["z_cal"] = calcular_z(datos["T"], datos["V_cal"])
datos["Pred_cal"] = np.where(datos["z_cal"] >= 0, "Falla", "Normal")

# Matrices de confusión usando solo pandas (pd.crosstab)
cm_dir = pd.crosstab(datos["Real"], datos["Pred_directo"], rownames=["Real"], colnames=["Predicho"])
cm_cal = pd.crosstab(datos["Real"], datos["Pred_cal"], rownames=["Real"], colnames=["Predicho"])

print("--- Matriz de Confusión (Vm directo) ---")
print(cm_dir)
print(f"Exactitud: {(datos['Real'] == datos['Pred_directo']).mean()*100:.1f}%")

print("\n--- Matriz de Confusión (V calibrada) ---")
print(cm_cal)
print(f"Exactitud: {(datos['Real'] == datos['Pred_cal']).mean()*100:.1f}%")