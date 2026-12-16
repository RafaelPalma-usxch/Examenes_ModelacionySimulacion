import numpy as np
import pandas as pd

# Función sigmoide y logit z
def calcular_z(T, V):
    return 0.10 * (T - 60) + 0.80 * (V - 4)

def sigmoide(z):
    return 1 / (1 + np.exp(-z))

# 1. Ensayo 3 con Vm directo
T_3, Vm_3 = 61, 4.25
z_3 = calcular_z(T_3, Vm_3)
p_3 = sigmoide(z_3)
decision_3 = "Alarma (Falla)" if p_3 >= 0.50 else "Sin alarma (Normal)"

print(f"Ensayo 3 (Vm directo): z = {z_3:.2f}, p = {p_3:.4f} -> {decision_3}")

# 2. Vibración mínima calibrada para umbral 0.50 (z = 0)
for T in [60, 64]:
    V_min = 4.0 - (0.10 / 0.80) * (T - 60)
    print(f"A T = {T}°C -> Vibración mínima calibrada V_min = {V_min:.2f} mm/s")