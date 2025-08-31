from sympy import symbols, Eq, solve
from pathlib import Path
import sys
import math
import numpy as np
from functools import partial
# current_dir = Path(__file__).parent
# sys.path.append(str(current_dir.parent.parent.parent))
from artworks.modules.normes.eurocodes.EC0.LM1 import diviser_chaussee_LM1
from artworks.modules.normes.geotechnique import *
from artworks.modules.rdm.sollicitations import *

def calcul_moments_appuis_1comp(moments_encastres, H, L, I1 = 5e3,I2 = 5e3,I3 = 5e3):
    """Cette fonction permet de calculer les moments en appuis du dalot à partir des moments encastrés en appui
       
    Args:
        moments_encastres (_type_): Dictionnaire contenant les moments encastrés
        H (float): la hauteur du schema mécanique
        L (float): la largeur du schema mécanique
        I1 (float, optional): Rigidité des barres du tablier. Defaults to 5e3.
        I2 (float, optional): Rigidité des barres des piédroits. Defaults to 5e3.
        I3 (float, optional): Rigidité des barres du radier. Defaults to 5e3.

    Returns:
        dict: Retourne un dictionnaire qui contient les valeurs des moments en appuis calculés
    """
    k1 = 2*I1/L
    k2 = 2*I2/H
    k3 = 2*I3/L
    m12 =  moments_encastres['m12']
    m14 =  moments_encastres['m14']
    m21 =  moments_encastres['m21']
    m23 =  moments_encastres['m23']
    m32 =  moments_encastres['m32']
    m34 =  moments_encastres['m34']
    m43 =  moments_encastres['m43']
    m41 =  moments_encastres['m41']
    a1, a2, a3, a4 = symbols('a_1 a_2 a_3 a_4')

    eq1 = Eq(k1*(2*a1 + a2) + k2*(2*a1 + a4),-(m12 + m14))
    eq2 = Eq(k1*(2*a2 + a1) + k2*(2*a2 + a3),-(m21 + m23))
    eq3 = Eq(k2*(2*a3 + a2) + k3*(2*a3 + a4),-(m32 + m34))
    eq4 = Eq(k3*(2*a4 + a3) + k2*(2*a4 + a1),-(m43 + m41))

    sol = solve((eq1,eq2,eq3,eq4),(a1,a2,a3,a4))
    solutions_values = []
    for val in sol.values():
        solutions_values.append(val)
        
    A1 = solutions_values[0]
    A2 = solutions_values[1]
    A3 = solutions_values[2]
    A4 = solutions_values[3]

    M12 = k1*(2*A1 + A2) + m12
    M14 = k2*(2*A1 + A4) + m14
    M21 = k1*(2*A2 + A1) + m21
    M23 = k2*(2*A2 + A3) + m23
    M32 = k2*(2*A3 + A2) + m32
    M34 = k3*(2*A3 + A4) + m34
    M43 = k3*(2*A4 + A3) + m43
    M41 = k2*(2*A4 + A1) + m41

    return {
       'M12':M12,
       'M14':M14,
       'M21':M21,
       'M23':M23,
       'M32':M32,
       'M34':M34,
       'M43':M43,
       'M41':M41
    }

def calcul_sollicitations_sous_charges_permanentes_1comp(et, er, ep, l, h, donnees_sol_remblai):
    # Dimensions du schéma statique
    L = l + ep
    H = h + er/2 + et/2
    poids_superstructures = 1.4
    poids_remblai = calcul_poids_remblai(donnees_sol=donnees_sol_remblai, H = h + et + er, D = l + 2*ep)
    poids_tablier = et * 25
    poids_radier = er * 25
    poids_piedroit = 2 * et * 25 * (h + et + er)/ (l + 2*ep)
    p1 = poids_superstructures + poids_remblai + poids_tablier
    p2 = p1 + poids_piedroit + poids_radier
    
    Ka = calcul_coef_poussee_terres_rankine(donnees_sol_remblai['phi'])
    gamma = donnees_sol_remblai['gamma']
    Hr = donnees_sol_remblai['hauteur']
    pt1 = Ka * gamma  *  (Hr + et/2)**2 /2
    pt2 = Ka * gamma  *  (Hr + h + et)**2 /2
    
    moments_encastres_tablier =  calcul_moments_encastres_sous_q(p1,L)
    m12, m21 = moments_encastres_tablier['M_1'], moments_encastres_tablier['M_2']
    
    moments_encastres_radier =  calcul_moments_encastres_sous_q(-p2,L)
    m43, m34 = moments_encastres_radier['M_1'], moments_encastres_radier['M_2']
    
    moments_encastres_piedroit_gauche =  calcul_moments_encastres_sous_q1_q2(pt2,pt1,H)
    m41, m14 = moments_encastres_piedroit_gauche['M_1'], moments_encastres_piedroit_gauche['M_2']
    moments_encastres_piedroit_droit =  calcul_moments_encastres_sous_q1_q2(-pt2,-pt1,H)
    m32, m23 = moments_encastres_piedroit_droit['M_1'], moments_encastres_piedroit_droit['M_2']
    
    
    moments_encastres = {
        'm12':m12, 
        'm21':m21,
        'm43':m43, 
        'm34':m34,
        'm41':m41, 
        'm14':m14,
        'm23':m23, 
        'm32':m32
    }
    
    I1 = (et * 1000)**3 * 1000 / 12
    I2 = (ep * 1000)**3 * 1000 / 12
    I3 = (er * 1000)**3 * 1000 / 12
    moments_appuis = calcul_moments_appuis_1comp(moments_encastres, H = h + et/2 + er/2 , L = l + ep, I1 = I1,I2 = I2,I3 = I3)
    M12 = moments_appuis['M12']
    M21 = moments_appuis['M21']
    M23 = moments_appuis['M23']
    M32 = moments_appuis['M32']
    M34 = moments_appuis['M34']
    M43 = moments_appuis['M43']
    M41 = moments_appuis['M41']
    M14 = moments_appuis['M14']
    
    # x_vals = np.linspace(-3,3,500)
    # y_vals = f(x_vals)
    # x_inner = x_vals[1:-1]
    # y_inner = y_vals[1:-1]
    # i_max_abs = np.argmax(np.abs(y_inner))
    # x_extreme = x_inner[i_max_abs]
    # print("x extreme = ",x_extreme)
    # y_extreme = y_inner[i_max_abs]
    # print("y extreme = ",y_extreme)
    
    Mm_t = calcul_moment_en_travee_sous_charge_q(x= L/2, l=L, q = p1, M1=M12, M2=M21) 
    moment_max_tablier = calcul_moment_max_en_travee_sous_charge_q(l=L, q = p1, M1=M12, M2=M21)
    Mmax_t = moment_max_tablier['Mmax']
    x_max_t = moment_max_tablier['x_max']
    # print(x_max_t)
    Mm_pg = calcul_moment_en_travee_sous_charge_q1_q2(x= H/2, l=H, q1 = pt2, q2=pt1, M1=M41, M2=M14)
    moment_max_piedroit_gauche = calcul_moment_max_en_travee_sous_charge_q1_q2(l=H, q1 = pt2, q2=pt1, M1=M41, M2=M14)
    Mmax_pg, x_max_pg = moment_max_piedroit_gauche['Mmax'], moment_max_piedroit_gauche['x_max']
    Mm_pd = calcul_moment_en_travee_sous_charge_q1_q2(x= H/2, l=H, q1 = -pt2, q2=-pt1, M1=M32, M2=M23)
    moment_max_piedroit_droit = calcul_moment_max_en_travee_sous_charge_q1_q2(l=H, q1 = -pt2, q2= -pt1, M1=M32, M2=M23) 
    Mmax_pd, x_max_pd = moment_max_piedroit_droit['Mmax'], moment_max_piedroit_droit['x_max']
    Mm_r = calcul_moment_en_travee_sous_charge_q(x= L/2, l=L, q = -p2, M1=M43, M2=M34) 
    moment_max_radier = calcul_moment_max_en_travee_sous_charge_q(l=L, q = -p2, M1=M43, M2=M34)
    Mmax_r = moment_max_radier['Mmax']
    x_max_r = moment_max_radier['x_max']
    # print(x_max_r)
    
    V12 = calcul_effort_tranchant_sous_charge_q(x=0, l=L, q=p1, M1=M12, M2=M21)
    V21 = calcul_effort_tranchant_sous_charge_q(x=L, l=L, q=p1, M1=M12, M2=M21)
    V43 = calcul_effort_tranchant_sous_charge_q(x=0, l=L, q=-p2, M1=M43, M2=M34)
    V34 = calcul_effort_tranchant_sous_charge_q(x=L, l=L, q=-p2, M1=M43, M2=M34)
    V41 = calcul_effort_tranchant_sous_charge_q1_q2(x=0,q1 = pt2, q2=pt1,l=H, M1=M41, M2=M14)
    V14 = calcul_effort_tranchant_sous_charge_q1_q2(x=H,q1 = pt2, q2=pt1,l=H, M1=M41, M2=M14)
    V32 = calcul_effort_tranchant_dues_aux_moments(l=H, M1=M32, M2=M23)
    V23 = calcul_effort_tranchant_dues_aux_moments(l=H, M1=M32, M2=M23)
    
    reactions_12 = calcul_reaction_aux_appuis_sous_charges_q(l=L, q=p1, M1=M12, M2=M21)
    R12, R21 = reactions_12['R1'], reactions_12['R2'] 
    reactions_43 = calcul_reaction_aux_appuis_sous_charges_q(l=L, q=-p2, M1=M43, M2=M34)
    R43, R34 = reactions_43['R1'], reactions_43['R2'] 
    
    return {
        'M12':round(M12,2), 
        'M21':round(M21,2), 
        'M23':round(M23,2), 
        'M32':round(M32,2), 
        'M34':round(M34,2), 
        'M43':round(M43,2), 
        'M41':round(M41,2), 
        'M14':round(M14,2), 
        'Mm_t': round(Mm_t,2),
        'Mmax_t': round(Mmax_t,2),
        'x_max_t': round(x_max_t,3),
        'Mm_pg': round(Mm_pg,2),
        'Mmax_pg': round(Mmax_pg,2),
        'x_max_pg': round(x_max_pg,3),
        'Mm_pd': round(Mm_pd,2),
        'Mmax_pd': round(Mmax_pd,2),
        'x_max_pd': round(x_max_pd,3),
        'Mm_r': round(Mm_r,2),
        'Mmax_r': round(Mmax_r,2),
        'x_max_r': round(x_max_r,3),
        'V12':round(V12,2), 
        'V21':round(V21,2), 
        'V43':round(V43,2), 
        'V34':round(V34,2), 
        'V41': round(V41,2),
        'V14': round(V14,2),
        'V32': round(V32,2),
        'V23': round(V23,2),
        'R12':round(R12,2), 
        'R21':round(R21,2), 
        'R43':round(R43,2), 
        'R34':round(R34,2), 
        'p1': round(p1,2),
        'p2': round(p2,2),
        'q1': round(pt2,2),
        'q2': round(pt1,2)
    }

# calcul_sollicitations_sous_charges_permanentes_1comp(et=0.2, er=0.2, ep=0.2, l=2.5, h=2, donnees_sol_remblai={
#     "phi": 30,
#     "gamma": 20,
#     "hauteur":1.5,
#     "type_sol":"Sable lâche"
# })

def calcul_sollicitations_sous_charges_TS_1comp(et, er, ep, l, h, lr, phi, Hr):
    """ Cette fonction permet de calculer les moments sur appuis sous charges TS d'un dalot à 1 compartiment
        
    Args:
        et (float): Epaisseur du tablier en (m)
        er (float): Epaisseur du radier en (m)
        ep (float): Epaisseur du piédroit en (m)
        l (float): Largeur de l'ouverture en (m)
        h (float): Hauteur de l'ouverture en (m)
        lr (float): Largeur roulable en (m)
        a (float): Position du convoi en (m)
        phi (float): Angle de frottement interne du sol de remblai (m)
        Hr (float): hauteur de remblai sur tablier (en m)

    Returns:
        dict: Dictionnaire contenant les moments en appuis dûs aux charges TS
    """
    I1 = (et * 1000)**3 * 1000 / 12
    I2 = (ep * 1000)**3 * 1000 / 12
    I3 = (er * 1000)**3 * 1000 / 12
    chaussee = diviser_chaussee_LM1(lr)
    if lr < 7:
        alpha1 = 0.8
        alpha_sup1 = 0.5
    elif lr >= 7:
        alpha1 = 0.9
        alpha_sup1 = 0.8
    
    Phi = math.degrees(math.pi/4) - phi/2
    Phi_rad = math.radians(Phi)
    
    p,pu = 0,0
    if len(chaussee['bandes']) == 1 :
        pu = alpha1 * chaussee['bandes'][0]['charges_concentrées'][0]['valeur'] 
        q_TS = lambda z: 2 * pu/( (3 + 2 * z * math.tan(Phi_rad))*(2.2 + z * math.tan(Phi_rad))  )
    elif len(chaussee['bandes']) == 2:
        pu = alpha1 * chaussee['bandes'][0]['charges_concentrées'][0]['valeur'] + alpha_sup1 * chaussee['bandes'][1]['charges_concentrées'][0]['valeur'] 
        # p = alpha1 * chaussee['bandes'][0]['charges_concentrées'][0]['valeur']
        if 5.4 <= lr < 6 :
            q_TS = lambda z : 2 * pu / ( (lr + 2 * z * math.tan(Phi_rad))*(2.2 + z * math.tan(Phi_rad))  )
        else:
            q_TS = lambda z : 2 * pu / ( (6 + 2 * z * math.tan(Phi_rad))*(2.2 + z * math.tan(Phi_rad))  )
    elif len(chaussee['bandes']) == 3:
        pu = alpha1 * chaussee['bandes'][0]['charges_concentrées'][0]['valeur'] + alpha_sup1 * chaussee['bandes'][1]['charges_concentrées'][0]['valeur'] \
              + alpha_sup1 * chaussee['bandes'][2]['charges_concentrées'][0]['valeur']
        q_TS = lambda z : 2 * p / ( (9 + 2 * z * math.tan(Phi_rad))*(2.2 + z * math.tan(Phi_rad))  )
    p = 2*pu/(2.2 * 3)
    L = l + ep
    H = h + et/2 + er/2
    charges_sous_radier = p
    q1 = q_TS(z= Hr + h + et/2 + er/2) 
    q2 = q_TS(z=Hr + et/2)
    b = 1.2
    
    moments_encastres_tablier = calcul_moments_encastres_sous_q(p, L)
    
    moments_encastres_piedroit_gauche = calcul_moments_encastres_sous_q1_q2(q1 = q1, q2 = q2, l = h + et/2 + er/2)
    m41, m14 = moments_encastres_piedroit_gauche['M_1'], moments_encastres_piedroit_gauche['M_2']
    moments_encastres_piedroit_droit = calcul_moments_encastres_sous_q1_q2(q1 = -q1, q2 = -q2, l = h + et/2 + er/2)
    m32, m23 = moments_encastres_piedroit_droit['M_1'], moments_encastres_piedroit_droit['M_2']
    
    moments_encastres_radier =  calcul_moments_encastres_sous_q(-charges_sous_radier,L)
    
    m12, m21 = moments_encastres_tablier['M_1'], moments_encastres_tablier['M_2']
    m43, m34 = moments_encastres_radier['M_1'], moments_encastres_radier['M_2']
    
    moments_encastres = {
        'm12':m12, 
        'm21':m21,
        'm43':m43, 
        'm34':m34,
        'm41':m41, 
        'm14':m14,
        'm23':m23, 
        'm32':m32
    }

    moments_appuis = calcul_moments_appuis_1comp(moments_encastres, H = h + et/2 + er/2 , L = L, I1 = I1,I2 = I2,I3 = I3)
    M12 = moments_appuis['M12']
    M21 = moments_appuis['M21']
    M23 = moments_appuis['M23']
    M32 = moments_appuis['M32']
    M34 = moments_appuis['M34']
    M43 = moments_appuis['M43']
    M41 = moments_appuis['M41']
    M14 = moments_appuis['M14']
    # Moments à mi portée de chaque travée du dalot
    Mm_t = calcul_moment_en_travee_sous_charge_q(x=L/2,l = L, q=p, M1=M12, M2=M21)
    Mm_pg = calcul_moment_en_travee_sous_charge_q1_q2(x=H/2, q1 = q1, q2 = q2, l = H, M1 = M41, M2=M14)
    moment_max_piedroit_gauche = calcul_moment_max_en_travee_sous_charge_q1_q2(q1 = q1, q2 = q2, l = H, M1 = M41, M2=M14)
    Mmax_pg, x_max_pg = moment_max_piedroit_gauche['Mmax'], moment_max_piedroit_gauche['x_max']
    Mm_pd = calcul_moment_en_travee_sous_charge_q1_q2(x=H/2, q1 = -q1, q2 = -q2, l = H, M1 = M32, M2=M23)
    moment_max_piedroit_droit = calcul_moment_max_en_travee_sous_charge_q1_q2(q1 = -q1, q2 = -q2, l = H, M1 = M32, M2=M23)
    Mmax_pd, x_max_pd = moment_max_piedroit_droit['Mmax'], moment_max_piedroit_droit['x_max']
    Mm_r = calcul_moment_en_travee_sous_charge_q(q = -charges_sous_radier, x=(L)/2, l = L, M1=M43, M2=M34 )
    moment_max_radier = calcul_moment_max_en_travee_sous_charge_q(l=L, q = -charges_sous_radier, M1=M43, M2=M34)
    Mmax_r = moment_max_radier['Mmax']
    x_max_r = moment_max_radier['x_max']
    # Moment max en travée du tablier
    moment_max_travee_tablier = calcul_moment_max_en_travee_sous_charge_q(l = L, q=p, M1=M12, M2=M21)
    Mmax_t, x_max_t = moment_max_travee_tablier['Mmax'], moment_max_travee_tablier['x_max']
    
    # V12_i1, V12_i2 = None, None
    # if a < L-b :
    #     V12_i1 = calcul_effort_tranchant_sous_charge_2P(x=a, l=L, a=a, b=1.2, p=p, M1=M12, M2=M21)
    #     V12_i2 = calcul_effort_tranchant_sous_charge_2P(x=a+b, l=L, a=a, b=1.2, p=p, M1=M12, M2=M21)
    # elif a < L :
    #     V12_i1 = calcul_effort_tranchant_sous_charge_P(x=a, l=L, a=a, p=p, M1=M12, M2=M21)
        
    V12 = calcul_effort_tranchant_sous_charge_q(x=0, l=L, q=p, M1=M12, M2=M21)
    V21 = calcul_effort_tranchant_sous_charge_q(x=L, l=L, q=p, M1=M12, M2=M21)
    V43 = calcul_effort_tranchant_sous_charge_q(x=0, l=L, q=-charges_sous_radier, M1=M43, M2=M34)
    V34 = calcul_effort_tranchant_sous_charge_q(x=L, l=L, q=-charges_sous_radier, M1=M43, M2=M34)
    V41 = calcul_effort_tranchant_sous_charge_q1_q2(x=0,q1 = q1, q2=q2,l=H, M1=M41, M2=M14)
    V14 = calcul_effort_tranchant_sous_charge_q1_q2(x=H,q1 = q1, q2=q2,l=H, M1=M41, M2=M14)
    V32 = calcul_effort_tranchant_dues_aux_moments(l=H, M1=M32, M2=M23)
    V23 = calcul_effort_tranchant_dues_aux_moments(l=H, M1=M32, M2=M23)
    
    reactions_12 = calcul_reaction_aux_appuis_sous_charges_q(l=L, q=p, M1=M12, M2=M21)
    R12, R21 = reactions_12['R1'], reactions_12['R2'] 
    reactions_43 = calcul_reaction_aux_appuis_sous_charges_q(l=L, q=-charges_sous_radier, M1=M43, M2=M34)
    R43, R34 = reactions_43['R1'], reactions_43['R2'] 
    
    return {
        'M12' : round(M12,2),
        'M21' : round(M21,2),
        'M23' : round(M23,2),
        'M32' : round(M32,2),
        'M34' : round(M34,2),
        'M43' : round(M43,2),
        'M41' : round(M41,2),
        'M14' : round(M14,2),
        'Mm_t': round(Mm_t,2),
        'Mmax_t': round(Mmax_t,2),
        'x_max_t': round(x_max_t,2),
        'Mmax_r': round(Mmax_r,2),
        'x_max_r': round(x_max_r,2),
        'Mm_pg': round(Mm_pg,2),
        'Mmax_pg': round(Mmax_pg,2),
        'x_max_pg': round(x_max_pg,3),
        'Mm_pd': round(Mm_pd,2),
        'Mmax_pd': round(Mmax_pd,2),
        'x_max_pd': round(x_max_pd,3),
        'Mm_r': round(Mm_r,2),
        'V12':round(V12,2), 
        'V21':round(V21,2), 
        'V43':round(V43,2), 
        'V34':round(V34,2),
        'V41': round(V41,2),
        'V14': round(V14,2),
        'V32': round(V32,2),
        'V23': round(V23,2), 
        'R12':round(R12,2), 
        'R21':round(R21,2), 
        'R43':round(R43,2), 
        'R34':round(R34,2), 
        'p1': round(p,2),
        'p2': round(charges_sous_radier,2),
        'q1': round(q1,2),
        'q2': round(q2,2)
    }
    
def calcul_sollicitations_sous_charges_TS_1comp_ponc(et, er, ep, l, h, lr, a, phi, Hr):
    """ Cette fonction permet de calculer les moments sur appuis sous charges TS d'un dalot à 1 compartiment
        
    Args:
        et (float): Epaisseur du tablier en (m)
        er (float): Epaisseur du radier en (m)
        ep (float): Epaisseur du piédroit en (m)
        l (float): Largeur de l'ouverture en (m)
        h (float): Hauteur de l'ouverture en (m)
        lr (float): Largeur roulable en (m)
        a (float): Position du convoi en (m)
        phi (float): Angle de frottement interne du sol de remblai (m)
        Hr (float): hauteur de remblai sur tablier (en m)

    Returns:
        dict: Dictionnaire contenant les moments en appuis dûs aux charges TS
    """
    I1 = (et * 1000)**3 * 1000 / 12
    I2 = (ep * 1000)**3 * 1000 / 12
    I3 = (er * 1000)**3 * 1000 / 12
    chaussee = diviser_chaussee_LM1(lr)
    if lr < 7:
        alpha1 = 0.8
        alpha_sup1 = 0.5
    elif lr >= 7:
        alpha1 = 0.9
        alpha_sup1 = 0.8
    
    Phi = math.degrees(math.pi/4) - phi/2
    Phi_rad = math.radians(Phi)
    
    p = 0
    if len(chaussee['bandes']) == 1 :
        p = alpha1 * chaussee['bandes'][0]['charges_concentrées'][0]['valeur']
        q_TS = lambda z: 2 * p/( (3 + 2 * z * math.tan(Phi_rad))*(2.2 + z * math.tan(Phi_rad))  )
    elif len(chaussee['bandes']) == 2:
        p = alpha1 * chaussee['bandes'][0]['charges_concentrées'][0]['valeur'] + alpha_sup1 * chaussee['bandes'][1]['charges_concentrées'][0]['valeur'] 
        # p = alpha1 * chaussee['bandes'][0]['charges_concentrées'][0]['valeur']
        if 5.4 <= lr < 6 :
            q_TS = lambda z : 2 * p / ( (lr + 2 * z * math.tan(Phi_rad))*(2.2 + z * math.tan(Phi_rad))  )
        else:
            q_TS = lambda z : 2 * p / ( (6 + 2 * z * math.tan(Phi_rad))*(2.2 + z * math.tan(Phi_rad))  )
    elif len(chaussee['bandes']) == 3:
        p = alpha1 * chaussee['bandes'][0]['charges_concentrées'][0]['valeur'] + alpha_sup1 * chaussee['bandes'][1]['charges_concentrées'][0]['valeur'] \
              + alpha_sup1 * chaussee['bandes'][2]['charges_concentrées'][0]['valeur']
        # p = alpha1 * chaussee['bandes'][0]['charges_concentrées'][0]['valeur']
        q_TS = lambda z : 2 * p / ( (9 + 2 * z * math.tan(Phi_rad))*(2.2 + z * math.tan(Phi_rad))  )
    
    L = l + ep
    H = h + et/2 + er/2
    charges_sous_radier = 2*p / (lr * L)
    q1 = q_TS(z= Hr + h + et/2 + er/2) 
    q2 = q_TS(z=Hr + et/2)
    b = 1.2
    if L < 10 :
        if b < L:
            if a > L-b :
                raise Exception(f"a ne doit pas depasser {L-b}")
            else:
                moments_encastres_tablier = calcul_moments_encastres_sous_2P(a, b, p, L, EI=I1)
        else:
            if a > L :
                raise Exception(f"a ne doit pas depasser {L}")
            else:
                moments_encastres_tablier = calcul_moments_encastres_sous_P(a, p, L)
    else:
        moments_encastres_tablier = calcul_moments_encastres_sous_P(a, 2*p, L)
    
    moments_encastres_piedroit_gauche = calcul_moments_encastres_sous_q1_q2(q1 = q1, q2 = q2, l = h + et/2 + er/2)
    m41, m14 = moments_encastres_piedroit_gauche['M_1'], moments_encastres_piedroit_gauche['M_2']
    moments_encastres_piedroit_droit = calcul_moments_encastres_sous_q1_q2(q1 = -q1, q2 = -q2, l = h + et/2 + er/2)
    m32, m23 = moments_encastres_piedroit_droit['M_1'], moments_encastres_piedroit_droit['M_2']
    
    moments_encastres_radier =  calcul_moments_encastres_sous_q(-charges_sous_radier,L)
    
    m12, m21 = moments_encastres_tablier['M_1'], moments_encastres_tablier['M_2']
    m43, m34 = moments_encastres_radier['M_1'], moments_encastres_radier['M_2']
    
    moments_encastres = {
        'm12':m12, 
        'm21':m21,
        'm43':m43, 
        'm34':m34,
        'm41':m41, 
        'm14':m14,
        'm23':m23, 
        'm32':m32
    }

    moments_appuis = calcul_moments_appuis_1comp(moments_encastres, H = h + et/2 + er/2 , L = L, I1 = I1,I2 = I2,I3 = I3)
    M12 = moments_appuis['M12']
    M21 = moments_appuis['M21']
    M23 = moments_appuis['M23']
    M32 = moments_appuis['M32']
    M34 = moments_appuis['M34']
    M43 = moments_appuis['M43']
    M41 = moments_appuis['M41']
    M14 = moments_appuis['M14']
    # Moments à mi portée de chaque travée du dalot
    Mm_t = calcul_moment_en_travee_sous_charges_2P(x=L/2, a=a , b=1.2 , l = L, p=p, M1=M12, M2=M21)
    Mm_pg = calcul_moment_en_travee_sous_charge_q1_q2(x=H/2, q1 = q1, q2 = q2, l = H, M1 = M41, M2=M14)
    moment_max_piedroit_gauche = calcul_moment_max_en_travee_sous_charge_q1_q2(q1 = q1, q2 = q2, l = H, M1 = M41, M2=M14)
    Mmax_pg, x_max_pg = moment_max_piedroit_gauche['Mmax'], moment_max_piedroit_gauche['x_max']
    Mm_pd = calcul_moment_en_travee_sous_charge_q1_q2(x=H/2, q1 = -q1, q2 = -q2, l = H, M1 = M32, M2=M23)
    moment_max_piedroit_droit = calcul_moment_max_en_travee_sous_charge_q1_q2(q1 = -q1, q2 = -q2, l = H, M1 = M32, M2=M23)
    Mmax_pd, x_max_pd = moment_max_piedroit_droit['Mmax'], moment_max_piedroit_droit['x_max']
    Mm_r = calcul_moment_en_travee_sous_charge_q(q = -charges_sous_radier, x=(L)/2, l = L, M1=M43, M2=M34 )
    moment_max_radier = calcul_moment_max_en_travee_sous_charge_q(l=L, q = -charges_sous_radier, M1=M43, M2=M34)
    Mmax_r = moment_max_radier['Mmax']
    x_max_r = moment_max_radier['x_max']
    # Moment max en travée du tablier
    moment_max_travee_tablier = calcul_moment_max_en_travee_sous_charges_2P(a=a , b=1.2 , l = L, p=p, M1=M12, M2=M21)
    Mmax_t, x_max_t = moment_max_travee_tablier['Mmax'], moment_max_travee_tablier['x_max']
    
    V12_i1, V12_i2 = None, None
    if a < L-b :
        V12_i1 = calcul_effort_tranchant_sous_charge_2P(x=a, l=L, a=a, b=1.2, p=p, M1=M12, M2=M21)
        V12_i2 = calcul_effort_tranchant_sous_charge_2P(x=a+b, l=L, a=a, b=1.2, p=p, M1=M12, M2=M21)
    elif a < L :
        V12_i1 = calcul_effort_tranchant_sous_charge_P(x=a, l=L, a=a, p=p, M1=M12, M2=M21)
        
    V12 = calcul_effort_tranchant_sous_charge_2P(x=0, l=L, a=a, b=1.2, p=p, M1=M12, M2=M21)
    V21 = calcul_effort_tranchant_sous_charge_2P(x=L, l=L, a=a, b=1.2, p=p, M1=M12, M2=M21)
    V43 = calcul_effort_tranchant_sous_charge_q(x=0, l=L, q=-charges_sous_radier, M1=M43, M2=M34)
    V34 = calcul_effort_tranchant_sous_charge_q(x=L, l=L, q=-charges_sous_radier, M1=M43, M2=M34)
    V41 = calcul_effort_tranchant_sous_charge_q1_q2(x=0,q1 = q1, q2=q2,l=H, M1=M41, M2=M14)
    V14 = calcul_effort_tranchant_sous_charge_q1_q2(x=H,q1 = q1, q2=q2,l=H, M1=M41, M2=M14)
    V32 = calcul_effort_tranchant_dues_aux_moments(l=H, M1=M32, M2=M23)
    V23 = calcul_effort_tranchant_dues_aux_moments(l=H, M1=M32, M2=M23)
    
    reactions_12 = calcul_reaction_aux_appuis_sous_charges_2P(a=a, b=b, l=L, p=p, M1=M12, M2=M21)
    R12, R21 = reactions_12['R1'], reactions_12['R2'] 
    reactions_43 = calcul_reaction_aux_appuis_sous_charges_q(l=L, q=-charges_sous_radier, M1=M43, M2=M34)
    R43, R34 = reactions_43['R1'], reactions_43['R2'] 
    
    return {
        'M12' : round(M12,2),
        'M21' : round(M21,2),
        'M23' : round(M23,2),
        'M32' : round(M32,2),
        'M34' : round(M34,2),
        'M43' : round(M43,2),
        'M41' : round(M41,2),
        'M14' : round(M14,2),
        'Mm_t': round(Mm_t,2),
        'Mmax_t': round(Mmax_t,2),
        'x_max_t': round(x_max_t,2),
        'Mmax_r': round(Mmax_r,2),
        'x_max_r': round(x_max_r,2),
        'Mm_pg': round(Mm_pg,2),
        'Mmax_pg': round(Mmax_pg,2),
        'x_max_pg': round(x_max_pg,3),
        'Mm_pd': round(Mm_pd,2),
        'Mmax_pd': round(Mmax_pd,2),
        'x_max_pd': round(x_max_pd,3),
        'Mm_r': round(Mm_r,2),
        'V12':round(V12,2), 
        'V12_i1':round(V12_i1,2) if V12_i1 else None, 
        'V12_i2':round(V12_i2,2) if V12_i2 else None, 
        'V21':round(V21,2), 
        'V43':round(V43,2), 
        'V34':round(V34,2),
        'V41': round(V41,2),
        'V14': round(V14,2),
        'V32': round(V32,2),
        'V23': round(V23,2), 
        'R12':round(R12,2), 
        'R21':round(R21,2), 
        'R43':round(R43,2), 
        'R34':round(R34,2), 
        'a': round(a,3),
        'p1': round(p,2),
        'p2': round(charges_sous_radier,2),
        'q1': round(q1,2),
        'q2': round(q2,2)
    }
    
def calcul_sollicitations_sous_charges_UDL_1comp(et, er, ep, l, h, lr, phi, Hr):
    """ Cette fonction permet de calculer les moments sur appuis sous charges UDL d'un dalot à 1 compartiment
        
    Args:
        et (float): Epaisseur du tablier en (m)
        er (float): Epaisseur du radier en (m)
        ep (float): Epaisseur du piédroit en (m)
        l (float): Largeur de l'ouverture en (m)
        h (float): Hauteur de l'ouverture en (m)
        lr (float): Largeur roulable en (m)
        phi (float): Angle de frottement interne du sol de remblai (m)
        Hr (float): hauteur de remblai sur tablier (en m)

    Returns:
        dict: Dictionnaire contenant les moments en appuis dûs aux charges UDL
    """
    L = l + ep
    H = h + et/2 + er/2
    b = 1.2
    if lr < 7:
        alpha1 = 0.5
        alpha_sup1 = 1.0
    elif lr >= 7:
        alpha1 = 0.7
        alpha_sup1 = 1.0
    
    chaussee = diviser_chaussee_LM1(lr)
    p = 0
    Phi = math.degrees(math.pi/4) - phi/2
    Phi_rad = math.radians(Phi)
    
    if len(chaussee['bandes']) == 1 :
        p = alpha1 * chaussee['bandes'][0]['charge_répartie']
    elif len(chaussee['bandes']) == 2:
        p = max(alpha1 * chaussee['bandes'][0]['charge_répartie'] , alpha_sup1 * chaussee['bandes'][1]['charge_répartie']) 
    elif len(chaussee['bandes']) == 3:
        p = max(alpha1 * chaussee['bandes'][0]['charge_répartie'] , alpha_sup1 * chaussee['bandes'][1]['charge_répartie'] \
              , alpha_sup1 * chaussee['bandes'][2]['charge_répartie'])
    p = max(p,chaussee['zone_residuelle'].get('charge_répartie',0))
    
    if lr > 3 :
        q_UDL = lambda z : (3 * alpha1 * 9 + (lr - 3) * alpha_sup1 * 2.5) / (lr + 2 * z * math.tan(Phi_rad))  
    
    q1 = q_UDL(z= Hr + h + et/2 + er/2)
    q2 = q_UDL(z=Hr + et/2)
    moments_encastres_tablier =  calcul_moments_encastres_sous_q(p, L)
    m12, m21 = moments_encastres_tablier['M_1'], moments_encastres_tablier['M_2']
    
    moments_encastres_piedroit_gauche = calcul_moments_encastres_sous_q1_q2(q1 = q1, q2 = q2 , l = h + et/2 + er/2)
    m41, m14 = moments_encastres_piedroit_gauche['M_1'], moments_encastres_piedroit_gauche['M_2']
    moments_encastres_piedroit_droit = calcul_moments_encastres_sous_q1_q2(q1 = -q1, q2 = -q2 , l = h + et/2 + er/2)
    m32, m23 = moments_encastres_piedroit_droit['M_1'], moments_encastres_piedroit_droit['M_2']
    
    moments_encastres_radier =  calcul_moments_encastres_sous_q(-p, L)
    m43, m34 = moments_encastres_radier['M_1'], moments_encastres_radier['M_2']
    
    moments_encastres = {
        'm12':m12, 
        'm21':m21,
        'm43':m43, 
        'm34':m34,
        'm41':m41, 
        'm14':m14,
        'm23':m23, 
        'm32':m32
    }
    
    I1 = (et * 1000)**3 * 1000 / 12
    I2 = (ep * 1000)**3 * 1000 / 12
    I3 = (er * 1000)**3 * 1000 / 12
    moments_appuis = calcul_moments_appuis_1comp(moments_encastres, H = H , L = L, I1 = I1,I2 = I2,I3 = I3)
    
    M12 = moments_appuis['M12']
    M21 = moments_appuis['M21']
    M23 = moments_appuis['M23']
    M32 = moments_appuis['M32']
    M34 = moments_appuis['M34']
    M43 = moments_appuis['M43']
    M41 = moments_appuis['M41']
    M14 = moments_appuis['M14']
    # Moments à mi portée de chaque travée du dalot
    Mm_t = calcul_moment_en_travee_sous_charge_q(q = p, x=(L)/2, l = L, M1=M12, M2=M21)
    moment_max_tablier = calcul_moment_max_en_travee_sous_charge_q(l=L, q = p, M1=M12, M2=M21)
    Mmax_t = moment_max_tablier['Mmax']
    x_max_t = moment_max_tablier['x_max']
    Mm_pg = calcul_moment_en_travee_sous_charge_q1_q2(x=H/2, q1 = q_UDL(z= Hr + h + et/2 + er/2), q2 = q_UDL(z=Hr + et/2), l =H, M1 = M41, M2=M14)
    moment_max_piedroit_gauche = calcul_moment_max_en_travee_sous_charge_q1_q2(q1 = q1, q2 = q2, l = H, M1 = M41, M2=M14)
    Mmax_pg, x_max_pg = moment_max_piedroit_gauche['Mmax'], moment_max_piedroit_gauche['x_max']
    Mm_pd = calcul_moment_en_travee_sous_charge_q1_q2(x=H/2, q1 = -q1, q2 = -q2, l = H, M1 = M32, M2=M23)
    moment_max_piedroit_droit = calcul_moment_max_en_travee_sous_charge_q1_q2(q1 = -q1, q2 = -q2, l = H, M1 = M32, M2=M23)
    Mmax_pd, x_max_pd = moment_max_piedroit_droit['Mmax'], moment_max_piedroit_droit['x_max']
    Mm_r = calcul_moment_en_travee_sous_charge_q(q = -p, x=l/2, l = L, M1=M43, M2=M34 )
    moment_max_radier = calcul_moment_max_en_travee_sous_charge_q(l=L, q = -p, M1=M43, M2=M34)
    Mmax_r = moment_max_radier['Mmax']
    x_max_r = moment_max_radier['x_max']
    
    V12 = calcul_effort_tranchant_sous_charge_q(x=0, l=L, q=p, M1=M12, M2=M21)
    V21 = calcul_effort_tranchant_sous_charge_q(x=L, l=L, q=p, M1=M12, M2=M21)
    V43 = calcul_effort_tranchant_sous_charge_q(x=0, l=L, q=-p, M1=M43, M2=M34)
    V34 = calcul_effort_tranchant_sous_charge_q(x=L, l=L, q=-p, M1=M43, M2=M34)
    V41 = calcul_effort_tranchant_sous_charge_q1_q2(x=0,q1 = q1, q2=q2,l=H, M1=M41, M2=M14)
    V14 = calcul_effort_tranchant_sous_charge_q1_q2(x=H,q1 = q1, q2=q2,l=H, M1=M41, M2=M14)
    V32 = calcul_effort_tranchant_dues_aux_moments(l=H, M1=M32, M2=M23)
    V23 = calcul_effort_tranchant_dues_aux_moments(l=H, M1=M32, M2=M23)
    
    reactions_12 = calcul_reaction_aux_appuis_sous_charges_q(q=p, l=L, M1=M12, M2=M21)
    R12, R21 = reactions_12['R1'], reactions_12['R2'] 
    reactions_43 = calcul_reaction_aux_appuis_sous_charges_q(l=L, q=-p, M1=M43, M2=M34)
    R43, R34 = reactions_43['R1'], reactions_43['R2'] 

    return {
        'M12' : round(M12,2),
        'M21' : round(M21,2),
        'M23' : round(M23,2),
        'M32' : round(M32,2),
        'M34' : round(M34,2),
        'M43' : round(M43,2),
        'M41' : round(M41,2),
        'M14' : round(M14,2),
        'Mmax_t': round(Mmax_t,2),
        'x_max_t': round(x_max_t,2),
        'Mm_t': round(Mm_t,2),
        'Mm_pg': round(Mm_pg,2),
        'Mmax_pg': round(Mmax_pg,2),
        'x_max_pg': round(x_max_pg,3),
        'Mm_pd': round(Mm_pd,2),
        'Mmax_pd': round(Mmax_pd,2),
        'x_max_pd': round(x_max_pd,3),
        'Mm_r': round(Mm_r,2),
        'Mmax_r': round(Mmax_r,2),
        'x_max_r': round(x_max_r,2),
        'V12':round(V12,2), 
        'V21':round(V21,2), 
        'V43':round(V43,2), 
        'V34':round(V34,2),
        'V41': round(V41,2),
        'V14': round(V14,2),
        'V32': round(V32,2),
        'V23': round(V23,2), 
        'R12':round(R12,2), 
        'R21':round(R21,2), 
        'R43':round(R43,2), 
        'R34':round(R34,2),
        'p1': round(p,2),
        'p2': round(p,2),
        'q2': round(q2,2),
        'q1': round(q1,2) 
    }

def calcul_sollicitations_max_sous_charges_TS_1comp(et, er, ep, l, h, lr, phi, Hr): 
    b = 1.2
    L = l + ep
    if L < 10 :
        if b < L:
            range_values = np.arange(0,(L - b), 0.02 * (L - b))
        else:
            range_values = np.arange(0, L , 0.02 * (L))
    else:
        range_values = np.arange(0,  L, 0.02 * (L))
    
    moments_sous_Mmax_travee = { 'Mmax_t':0 }
    for a in range_values:
        sollicitations = calcul_sollicitations_sous_charges_TS_1comp_ponc(et, er, ep, l, h, lr, a, phi, Hr)
        if abs(sollicitations['Mmax_t']) > abs(moments_sous_Mmax_travee['Mmax_t']) :
            moments_sous_Mmax_travee = sollicitations
    
    return moments_sous_Mmax_travee

