from scipy.optimize import fsolve
import numpy as np
from pathlib import Path
import math

def calcul_coef_poussee_terres_rankine(phi):
    return math.tan(math.radians(45 - phi/2))**2

def calcul_poids_remblai(donnees_sol,H,D):
    p = H/D
    phi = donnees_sol['phi']
    gamma_remblai = donnees_sol['gamma']
    type_sol_remblai = donnees_sol['type_sol']
    Hr = donnees_sol['hauteur']
    Ka = calcul_coef_poussee_terres_rankine(phi)
    if "roche" in type_sol_remblai.lower():
        R = 1
    else:
        R = 0.7
    mu = math.tan(math.radians(phi))
    epsilon =  1

    def f(x):
        return np.exp(epsilon * 2 * Ka * mu * x/D) - (epsilon * 2 * Ka * mu  * x/D) - 1 - (epsilon * 2 * Ka * mu * p *R) 
    # Essayer avec différents points initiaux
    try:
        Ht = fsolve(f, 0.05)  # Essayez 1.5 au lieu de 1
    except ValueError:
        Ht = H + 0.02
    if Ht > Hr :
        Cr = (np.exp(epsilon * 2 * Ka * mu * Hr/D) - 1)/(epsilon * 2 * Ka * mu * Hr/D)
    else:
        Cr = (np.exp(epsilon * 2 * Ka * mu * Ht/D) - 1)/(epsilon * 2 * Ka * mu * Hr/D) + np.exp(epsilon * 2 * Ka * mu * Ht/D)*(Hr - Ht)/Hr

    ki = 1
    return ki * Cr * gamma_remblai * Hr * D
