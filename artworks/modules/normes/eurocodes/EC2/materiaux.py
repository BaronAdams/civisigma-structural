import sys
import math
import os
import re
import pandas as pd
from pathlib import Path
from sympy import symbols, solve, Eq
from typing import Literal, TypedDict

class EcDict(TypedDict):
    εc2:float
    εc3: float

# current_dir = Path(__file__).parent
# sys.path.append(str(current_dir.parent.parent.parent.parent))
from artworks.utils.maths import *
from artworks.utils.types import *
from artworks.utils.paths import resource_path


def caracteristiques_materiaux(classe_beton:Concrete_Class, classe_ciment:Cement_Class, RH:Literal["80%","50%"], ho:float, t:int):
    pass

def calcul_ε_ud(ductilite: Literal["A","B","C"])->float:
    if ductilite == "A": return 22.5/1000
    if ductilite == "B": return 45/1000
    if ductilite == "C": return 67.5/1000
    
def calcul_ε_cu(fck: float)->float:
    if fck <= 50: return 3.5/1000 
    elif fck == 55: return 3.1/1000 
    elif fck == 60: return 2.9/1000 
    elif fck == 70: return 2.7/1000
    elif fck == 80: return 2.6/1000
    elif fck == 90: return 2.6/1000
    
def calcul_ε_c(fck: float)-> EcDict:
    if fck <= 50: return { 'εc2': 2.0/1000 ,'εc3':1.75/1000 }
    elif fck == 55: return { 'εc2': 2.2/1000 ,'εc3':1.8/1000 }
    elif fck == 60: return { 'εc2': 2.3/1000 ,'εc3':1.9/1000 }
    elif fck == 70: return { 'εc2': 2.4/1000,'εc3':2.0/1000 }
    elif fck == 80: return { 'εc2': 2.5/1000,'εc3':2.2/1000 }
    elif fck == 90: return { 'εc2': 2.6/1000,'εc3':2.3/1000 }

def extract_steel_info(classe_acier: Steel_Class):
    pattern = r"S(\d+)([A-Z]+)"
    match = re.match(pattern, classe_acier)
    
    if match:
        return int(match.group(1)), match.group(2)
    else:
        return None,None

def calcul_resistance_moyenne_compression(fc28:float, classe_ciment:Cement_Class ="32.5N", t:int = 28):
    fcm_28 = fc28 + 8
    if classe_ciment.endswith("R"):
        s = 0.20
    elif classe_ciment.endswith("N"):
        s = 0.25
    elif classe_ciment.endswith("S"):
        s = 0.28
    
    if t == 28:
        return fcm_28
    else:
        return round(math.exp(s*(1 - math.sqrt(28/t))) * fcm_28, 2 )

def calcul_resistance_caracteristique_compression(classe_beton: Concrete_Class, classe_ciment: Cement_Class ="32.5N", t:int = 28):
    fc28_str = classe_beton.upper().replace("C","").split("/")[0]
    fc28 = int(fc28_str)
    fcm_t = calcul_resistance_moyenne_compression(fc28, classe_ciment, t)
        
    if t == 28:
        return fc28
    else:
        return fcm_t - 8

def calcul_resistance_traction_28j(classe_beton: Concrete_Class):
    fck = int(classe_beton.upper().replace("C","").split("/")[0])
    fcm = fck + 8
    
    if fck <= 50:
        return round(0.3 * fck**(2/3), 2)
    else:
        return round(2.12 * math.log10(1 + fcm/10), 2)


def calcul_resistance_caracteristique_traction_ordre_005(classe_beton: Concrete_Class):
    fctm = calcul_resistance_traction_28j(classe_beton)
    return round(0.7 * fctm, 2)

def calcul_resistance_caracteristique_traction_ordre_095(classe_beton: Concrete_Class):
    fctm = calcul_resistance_traction_28j(classe_beton)
    return round(1.3 * fctm, 2)

def calcul_resistance_traction(classe_beton: Concrete_Class):
    fctk_005 = calcul_resistance_caracteristique_traction_ordre_005(classe_beton)
    alpha_ct = 1
    gamma_c = 1.5 # Il vaut 1.2 pour les situatuons accidentelle
    fctd = alpha_ct * fctk_005 / gamma_c
    return round(fctd,2)

def calcul_contrainte_compression_partie_rectiligne_diagramme_parabole_rectangle(classe_beton: Concrete_Class, classe_ciment: Cement_Class ="32.5N", t:int = 28):
    alpha_cc = 1
    gamma_c = 1.5
    fck = calcul_resistance_caracteristique_compression(classe_beton, classe_ciment, t)
    fcd = alpha_cc * fck / gamma_c
    return round(fcd,2)

def calcul_fluage(classe_beton:Concrete_Class, classe_ciment:Cement_Class, RH:Literal["80%","50%"], ho:float, t:int):
    classe_ciment_single = classe_ciment[-1]
    legend_title = classe_beton.upper().replace("/","-")
    fluage_csv_file = f"fluage-{RH}-{classe_ciment_single}.csv"
    fluage_csv_path = resource_path(os.path.join("artworks","data", "csv", fluage_csv_file))
    ho_csv_file = f"ho-{RH}-{legend_title}.csv"
    ho_csv_path = resource_path(os.path.join("artworks","data", "csv", ho_csv_file))

    df_fluage = pd.read_csv(fluage_csv_path)
    df_ho = pd.read_csv(ho_csv_path)
                    
    df_fluage["x"] = df_fluage["x"].str.replace(',','.').astype(float)
    df_fluage["y"] = df_fluage["y"].str.replace(',','.').astype(float)
    df_ho["x"] = df_ho["x"].str.replace(',','.').astype(float)
    df_ho["y"] = df_ho["y"].str.replace(',','.').astype(float)
    
    t1x, t2x, t1y, t2y = find_y_nearest_points(df_fluage, t)
    phi_t = log_interpolate(t, t1y, t2y, t1x, t2x)
    x, y = symbols('x y')
    
    a = t - 100
    b = 0 - phi_t 
    c = phi_t*100
    x_eq = solve(Eq(a*x + b*y  + c, 0),x)[0]
    
    h1x, h2x, h1y, h2y = find_x_nearest_points(df_ho, ho)
    t_h = interpolate_y(ho, h1x, h1y, h2x, h2y)
    # print(t_h)
    # phi_h = log_interpolate(ho, h1x, h2x, h1y, h2y)
    
    return round((np.log(t_h) - np.log(100))*phi_t/(np.log(t)-np.log(100)),2)

def calcul_module_secant_de_deformation(classe_beton, classe_ciment="32.5N", t=28):
    """Cette fonction permet de calculer le module secant de deformation instantanée du béton Ecm(t)

    Args:
        classe_beton (str): Classe du béton
        classe_ciment (str, optional): Classe du ciment. Par defaut vaut "32.5N".
        t (int, optional): Age du béton. Par defaut vaut 28 jours.

    Returns:
        float: _description_
    """
    fc28_str = classe_beton.upper().replace("C","").split("/")[0]
    fc28 = int(fc28_str)
    fcm = calcul_resistance_moyenne_compression(fc28, classe_ciment)
    fcm_t = calcul_resistance_moyenne_compression(fc28, classe_ciment, t)
    Ecm = 22000 * (fcm/10)**0.3
    if t == 28:
        return round(Ecm,2)
    else:
        return round(Ecm * (fcm_t/fcm)**0.3,2)

def calcul_module_effectif_tangent(classe_beton, classe_ciment, RH, ho, t):
    Ecm_t = calcul_module_secant_de_deformation(classe_beton, classe_ciment, t)
    phi_t = calcul_fluage(classe_beton,classe_ciment,RH,ho,t)
    return round(Ecm_t / ( 1 + phi_t ),2)

def calcul_humidite_relative(classe_exposition):
    if classe_exposition in ["XC2","XC3","XD1","XS1","XF1","XF3"]:
        return "80%"
    else:
        return "50%"