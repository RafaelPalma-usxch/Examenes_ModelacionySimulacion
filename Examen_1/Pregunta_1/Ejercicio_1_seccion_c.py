import numpy as np
import pandas as pd

# 1. Funciones del modelo
def calcular_z(T, V):
    return 0.10 * (T - 60) + 0.80 * (V - 4)

def sigmoide(z):
    return 1 / (1 + np.exp(-z))

# 2. Datos de los 8 ensayos y calibración
datos = pd.DataFrame({
    "Ensayo": [1, 2, 3, 4, 5, 6, 7, 8],
    "T": [64, 62, 61, 60, 61, 60, 56, 65],
    "Vm": [4.50, 4.50, 4.25, 4.25, 4.00, 3.75, 4.00, 4.00],
    "Real": ["Falla", "Falla", "Falla", "Normal", "Normal", "Normal", "Normal", "Normal"]
})

datos["V_cal"] = datos["Vm"] - 0.50
datos["z_directo"] = calcular_z(datos["T"], datos["Vm"])
datos["z_cal"] = calcular_z(datos["T"], datos["V_cal"])
datos["p_cal"] = sigmoide(datos["z_cal"])

# 3. Comparación de umbrales 0.50 vs 0.46 con lectura calibrada
print("COMPARACIÓN DE UMBRALES (LECTURA CALIBRADA)")
for u in [0.50, 0.46]:
    pred = np.where(datos["p_cal"] >= u, "Falla", "Normal")
    vp = ((datos["Real"] == "Falla") & (pred == "Falla")).sum()
    fn = ((datos["Real"] == "Falla") & (pred == "Normal")).sum()
    fp = ((datos["Real"] == "Normal") & (pred == "Falla")).sum()
    print(f"Umbral {u:.2f} -> Fallas detectadas: {vp}/3 (FN={fn}) | Falsas alarmas (FP): {fp}")

# 4. Umbral equivalente ingresando Vm directo (sin calibrar) para imitar umbral 0.50 calibrado
z_equiv = 0.80 * 0.50  # 0.40
umbral_equiv = sigmoide(z_equiv)
print(f"\nAJUSTE SIN RECALIBRAR Vm")
print(f"z de activación = {z_equiv:.2f} -> Umbral equivalente = {umbral_equiv:.4f}")

# Comprobación de que dan exactamente los mismos resultados
pred_cal_050 = np.where(datos["z_cal"] >= 0, "Falla", "Normal")
pred_dir_equiv = np.where(sigmoide(datos["z_directo"]) >= umbral_equiv, "Falla", "Normal")
print("Coincidencia con la regla calibrada (u=0.50):", np.array_equal(pred_cal_050, pred_dir_equiv))