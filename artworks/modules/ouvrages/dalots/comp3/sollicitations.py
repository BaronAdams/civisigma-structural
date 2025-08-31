from sympy import symbols, Eq, solve
from pathlib import Path
import sys
import math
import numpy as np
current_dir = Path(__file__).parent
sys.path.append(str(current_dir.parent.parent.parent))
from artworks.modules.normes.eurocodes.EC0.LM1 import diviser_chaussee_LM1
from artworks.modules.normes.geotechnique import *
from artworks.modules.rdm.sollicitations import *

def calcul_moments_appuis(moments_encastres, H, L, I1 = 5e3,I2 = 5e3,I3 = 5e3):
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
    m18 =  moments_encastres['m18']
    m21 =  moments_encastres['m21']
    m23 =  moments_encastres['m23']
    m27 =  moments_encastres['m27']
    m32 =  moments_encastres['m32']
    m34 =  moments_encastres['m34']
    m36 =  moments_encastres['m36']
    m43 =  moments_encastres['m43']
    m45 =  moments_encastres['m45']
    m54 =  moments_encastres['m54']
    m56 =  moments_encastres['m56']
    m65 =  moments_encastres['m65']
    m67 =  moments_encastres['m67']
    m63 =  moments_encastres['m63']
    m76 =  moments_encastres['m76']
    m78 =  moments_encastres['m78']
    m72 =  moments_encastres['m72']
    m87 =  moments_encastres['m87']
    m81 =  moments_encastres['m81']
    
    a1, a2, a3, a4, a5, a6, a7, a8 = symbols('a_1 a_2 a_3 a_4 a_5 a_6 a_7 a_8')
    eqs = [
        Eq((2*k1 + 2*k2)*a1 + k1*a2 + k2*a8, -(m18 + m12)),
        Eq((4*k1 + 2*k2)*a2 + k1*a1 + k1*a3 + k2*a7, -(m21 + m23 + m27)),
        Eq((4*k1 + 2*k2)*a3 + k1*a2 + k1*a4 + k2*a6, -(m32 + m34 + m36)),
        Eq((2*k1 + 2*k2)*a4 + k1*a3 + k2*a5, -(m43 + m45)),
        Eq((2*k3 + 2*k2)*a5 + k3*a6 + k2*a4, -(m54 + m56)),
        Eq((4*k3 + 2*k2)*a6 + k3*a5 + k3*a7 + k2*a3, -(m65 + m67 + m63)),
        Eq((4*k3 + 2*k2)*a7 + k3*a6 + k3*a8 + k2*a2, -(m76 + m78 + m72)),
        Eq((2*k3 + 2*k2)*a8 + k3*a7 + k2*a1, -(m87 + m81))
    ]
    
    sol = solve(eqs, (a1,a2,a3,a4,a5,a6,a7,a8))
    solutions_values = []
    for val in sol.values():
        solutions_values.append(val)
        
    A1 = solutions_values[0]
    A2 = solutions_values[1]
    A3 = solutions_values[2]
    A4 = solutions_values[3]
    A5 = solutions_values[4]
    A6 = solutions_values[5]
    A7 = solutions_values[6]
    A8 = solutions_values[7]

    M12 = k1*(2*A1 + A2) + m12
    M18 = k2*(2*A1 + A8) + m18
    M21 = k1*(2*A2 + A1) + m21
    M23 = k1*(2*A2 + A3) + m23
    M27 = k2*(2*A2 + A7) + m27
    M32 = k1*(2*A3 + A2) + m32
    M34 = k1*(2*A3 + A4) + m34
    M36 = k2*(2*A3 + A6) + m36
    M43 = k1*(2*A4 + A3) + m43
    M45 = k2*(2*A4 + A5) + m45
    M54 = k2*(2*A5 + A4) + m54
    M56 = k3*(2*A5 + A6) + m56
    M65 = k3*(2*A6 + A5) + m65
    M67 = k3*(2*A6 + A7) + m67
    M63 = k2*(2*A6 + A3) + m63
    M76 = k3*(2*A7 + A6) + m76
    M78 = k3*(2*A7 + A8) + m78
    M72 = k2*(2*A7 + A2) + m72
    M87 = k3*(2*A8 + A7) + m87
    M81 = k2*(2*A8 + A1) + m81
    
    return {
        'M12' : round(M12,2),
        'M18' : round(M18,2),
        'M21' : round(M21,2),
        'M23' : round(M23,2),
        'M27' : round(M27,2),
        'M32' : round(M32,2),
        'M34' : round(M34,2),
        'M36' : round(M36,2),
        'M43' : round(M43,2),
        'M45' : round(M45,2),
        'M54' : round(M54,2),
        'M56' : round(M56,2),
        'M65' : round(M65,2),
        'M67' : round(M67,2),
        'M63' : round(M63,2),
        'M76' : round(M76,2),
        'M78' : round(M78,2),
        'M72' : round(M72,2),
        'M87' : round(M87,2),
        'M81' : round(M81,2),
    }

def calcul_sollicitations_sous_charges_permanentes_3comp(et, er, ep, l, h, donnees_sol_remblai,poids_superstructures=1.4):
    # Dimensions du schéma statique
    L = l + ep
    H = h + er/2 + et/2
    poids_remblai = calcul_poids_remblai(donnees_sol=donnees_sol_remblai, H = h + et + er, D = 3*l + 4*ep)
    poids_tablier = et * 25
    poids_radier = er * 25
    poids_piedroit = 4 * et * 25 * (h + et + er) / (3*l + 4*ep)
    p1 = poids_superstructures + poids_remblai + poids_tablier
    p2 = p1 + poids_piedroit + poids_radier
    
    Ka = calcul_coef_poussee_terres_rankine(donnees_sol_remblai['phi'])
    gamma = donnees_sol_remblai['gamma']
    Hr = donnees_sol_remblai['hauteur']
    pt1 = Ka * gamma  *  (Hr + et/2)**2 /2
    pt2 = Ka * gamma  *  (Hr + h + et)**2 /2
    
    moments_encastres_travee1_tablier =  calcul_moments_encastres_sous_q(p1,L)
    m12, m21 = moments_encastres_travee1_tablier['M_1'], moments_encastres_travee1_tablier['M_2']
    moments_encastres_travee2_tablier =  calcul_moments_encastres_sous_q(p1,L)
    m23, m32 = moments_encastres_travee2_tablier['M_1'], moments_encastres_travee2_tablier['M_2']
    moments_encastres_travee3_tablier =  calcul_moments_encastres_sous_q(p1,L)
    m34, m43 = moments_encastres_travee3_tablier['M_1'], moments_encastres_travee3_tablier['M_2']
    
    moments_encastres_travee1_radier =  calcul_moments_encastres_sous_q(-p2,L)
    m87, m78 = moments_encastres_travee1_radier['M_1'], moments_encastres_travee1_radier['M_2']
    moments_encastres_travee2_radier =  calcul_moments_encastres_sous_q(-p2,L)
    m76, m67 = moments_encastres_travee2_radier['M_1'], moments_encastres_travee2_radier['M_2']
    moments_encastres_travee3_radier =  calcul_moments_encastres_sous_q(-p2,L)
    m65, m56 = moments_encastres_travee3_radier['M_1'], moments_encastres_travee3_radier['M_2']
    
    moments_encastres_piedroit_gauche =  calcul_moments_encastres_sous_q1_q2(pt2,pt1,H)
    m81, m18 = moments_encastres_piedroit_gauche['M_1'], moments_encastres_piedroit_gauche['M_2']
    moments_encastres_piedroit_droit =  calcul_moments_encastres_sous_q1_q2(-pt2,-pt1,H)
    m54, m45 = moments_encastres_piedroit_droit['M_1'], moments_encastres_piedroit_droit['M_2']
    
    m27, m72, m36, m63 = 0, 0, 0, 0
    
    moments_encastres = {
        'm12':m12,
        'm18':m18,
        'm21':m21,
        'm23':m23,
        'm27':m27,
        'm32':m32,
        'm34':m34,
        'm34':m36,
        'm43':m43,
        'm45':m45,
        'm54':m54,
        'm56':m56,
        'm65':m65,
        'm67':m67,
        'm63':m63,
        'm76':m76,
        'm72':m72,
        'm78':m78,
        'm87':m87,
        'm81':m81,
    }
    
    I1 = (et * 1000)**3 * 1000 / 12
    I2 = (ep * 1000)**3 * 1000 / 12
    I3 = (er * 1000)**3 * 1000 / 12
    moments_appuis = calcul_moments_appuis(moments_encastres, H = h + et/2 + er/2 , L = l + ep, I1 = I1,I2 = I2,I3 = I3)
    M12 = moments_appuis['M12']
    M18 = moments_appuis['M18']
    M21 = moments_appuis['M21']
    M23 = moments_appuis['M23']
    M27 = moments_appuis['M27']
    M32 = moments_appuis['M32']
    M34 = moments_appuis['M34']
    M36 = moments_appuis['M36']
    M43 = moments_appuis['M43']
    M45 = moments_appuis['M45']
    M54 = moments_appuis['M54']
    M56 = moments_appuis['M56']
    M65 = moments_appuis['M65']
    M67 = moments_appuis['M67']
    M63 = moments_appuis['M63']
    M76 = moments_appuis['M76']
    M78 = moments_appuis['M78']
    M72 = moments_appuis['M72']
    M87 = moments_appuis['M87']
    M81 = moments_appuis['M81']  
      
    Mm_t_t1 = calcul_moment_en_travee_sous_charge_q(x= L/2, l=L, q = p1, M1=M12, M2=M21) 
    moment_max_travee1_tablier = calcul_moment_max_en_travee_sous_charge_q(l=L, q = p1, M1=M12, M2=M21)
    Mmax_t_t1 = moment_max_travee1_tablier['Mmax']
    x_max_t_t1 = moment_max_travee1_tablier['x_max']
    
    Mm_t_t2 = calcul_moment_en_travee_sous_charge_q(x= L/2, l=L, q = p1, M1=M23, M2=M32) 
    moment_max_travee2_tablier = calcul_moment_max_en_travee_sous_charge_q(l=L, q = p1, M1=M23, M2=M32)
    Mmax_t_t2 = moment_max_travee2_tablier['Mmax']
    x_max_t_t2 = moment_max_travee2_tablier['x_max']
    
    Mm_t_t3 = calcul_moment_en_travee_sous_charge_q(x= L/2, l=L, q = p1, M1=M34, M2=M43) 
    moment_max_travee3_tablier = calcul_moment_max_en_travee_sous_charge_q(l=L, q = p1, M1=M34, M2=M43)
    Mmax_t_t3 = moment_max_travee3_tablier['Mmax']
    x_max_t_t3 = moment_max_travee3_tablier['x_max']
    
    
    Mmax_t = max(abs(Mmax_t_t1), abs(Mmax_t_t2), abs(Mmax_t_t3))
    if Mmax_t == abs(Mmax_t_t1):
        Mmax_t = Mmax_t_t1
        x_max_t = x_max_t_t1
    elif Mmax_t == abs(Mmax_t_t2):
        Mmax_t = Mmax_t_t2
        x_max_t = x_max_t_t2 + L
    else:
        Mmax_t = Mmax_t_t3
        x_max_t = x_max_t_t3 + 2*L
    
    Mm_pg = calcul_moment_en_travee_sous_charge_q1_q2(x= H/2, l=H, q1 = pt2, q2=pt1, M1=M81, M2=M18) 
    moment_max_piedroit_gauche = calcul_moment_max_en_travee_sous_charge_q1_q2(q1 = pt2, q2 = pt1, l = H, M1 = M81, M2=M18)
    Mmax_pg, x_max_pg = moment_max_piedroit_gauche['Mmax'], moment_max_piedroit_gauche['x_max']
    Mm_pd = calcul_moment_en_travee_sous_charge_q1_q2(x=H/2, q1 = -pt2, q2 = -pt1, l = H, M1 = M54, M2=M45)
    moment_max_piedroit_droit = calcul_moment_max_en_travee_sous_charge_q1_q2(q1 = -pt2, q2 = -pt1, l = H, M1 = M54, M2=M45)
    Mmax_pd, x_max_pd = moment_max_piedroit_droit['Mmax'], moment_max_piedroit_droit['x_max']  
    Mm_pi1 = (M72 + M27)/2 
    Mm_pi2 = (M63 + M36)/2 
    
    Mm_r_t1 = calcul_moment_en_travee_sous_charge_q(x= L/2, l=L, q = -p2, M1=M87, M2=M78) 
    moment_max_travee1_radier = calcul_moment_max_en_travee_sous_charge_q(l=L, q = -p2, M1=M87, M2=M78)
    Mmax_r_t1 = moment_max_travee1_radier['Mmax']
    x_max_r_t1 = moment_max_travee1_radier['x_max']
    
    Mm_r_t2 = calcul_moment_en_travee_sous_charge_q(x= L/2, l=L, q = -p2, M1=M76, M2=M67) 
    moment_max_travee2_radier = calcul_moment_max_en_travee_sous_charge_q(l=L, q = -p2, M1=M76, M2=M67)
    Mmax_r_t2 = moment_max_travee2_radier['Mmax']
    x_max_r_t2 = moment_max_travee2_radier['x_max']
    
    Mm_r_t3 = calcul_moment_en_travee_sous_charge_q(x= L/2, l=L, q = -p2, M1=65, M2=M56) 
    moment_max_travee3_radier = calcul_moment_max_en_travee_sous_charge_q(l=L, q = -p2, M1=65, M2=M56)
    Mmax_r_t3 = moment_max_travee3_radier['Mmax']
    x_max_r_t3 = moment_max_travee3_radier['x_max']
    
    Mmax_r = max(abs(Mmax_r_t1), abs(Mmax_r_t2), abs(Mmax_r_t3))
    if Mmax_r == abs(Mmax_r_t1):
        Mmax_r = Mmax_r_t1
        x_max_r = x_max_r_t1
    elif Mmax_r == abs(Mmax_r_t2):
        Mmax_r = Mmax_r_t2
        x_max_r = x_max_r_t2 + L
    else :
        Mmax_r = Mmax_r_t3
        x_max_r = x_max_r_t3 + 3*L
    
    V12 = calcul_effort_tranchant_sous_charge_q(x=0, l=L, q=p1, M1=M12, M2=M21)
    V21 = calcul_effort_tranchant_sous_charge_q(x=L, l=L, q=p1, M1=M12, M2=M21)
    V23 = calcul_effort_tranchant_sous_charge_q(x=0, l=L, q=p1, M1=M23, M2=M32)
    V32 = calcul_effort_tranchant_sous_charge_q(x=L, l=L, q=p1, M1=M23, M2=M32)
    V34 = calcul_effort_tranchant_sous_charge_q(x=0, l=L, q=p1, M1=M34, M2=M43)
    V43 = calcul_effort_tranchant_sous_charge_q(x=L, l=L, q=p1, M1=M34, M2=M43)
    
    V87 = calcul_effort_tranchant_sous_charge_q(x=0, l=L, q=-p2, M1=M87, M2=M78)
    V78 = calcul_effort_tranchant_sous_charge_q(x=L, l=L, q=-p2, M1=M87, M2=M78)
    V76 = calcul_effort_tranchant_sous_charge_q(x=0, l=L, q=-p2, M1=M76, M2=M67)
    V67 = calcul_effort_tranchant_sous_charge_q(x=L, l=L, q=-p2, M1=M76, M2=M67)
    V65 = calcul_effort_tranchant_sous_charge_q(x=0, l=L, q=-p2, M1=M65, M2=M56)
    V56 = calcul_effort_tranchant_sous_charge_q(x=L, l=L, q=-p2, M1=M65, M2=M56)
    
    V81 = calcul_effort_tranchant_sous_charge_q1_q2(x=0,q1=pt2,q2=pt1, l=H, M1=M81, M2=M18) 
    V18 = calcul_effort_tranchant_sous_charge_q1_q2(x=H,q1=pt2,q2=pt1, l=H, M1=M81, M2=M18)
    V72 = calcul_effort_tranchant_dues_aux_moments(l=H, M1=M72, M2=M27)
    V27 = calcul_effort_tranchant_dues_aux_moments(l=H, M1=M72, M2=M27)
    V63 = calcul_effort_tranchant_dues_aux_moments(l=H, M1=M63, M2=M36)
    V36 = calcul_effort_tranchant_dues_aux_moments(l=H, M1=M63, M2=M36)
    V54 = calcul_effort_tranchant_dues_aux_moments(l=H, M1=M54, M2=M45)
    V45 = calcul_effort_tranchant_dues_aux_moments(l=H, M1=M54, M2=M45)
    
    reactions_12 = calcul_reaction_aux_appuis_sous_charges_q(l=L, q=p1, M1=M12, M2=M21)
    R12, R21 = reactions_12['R1'], reactions_12['R2'] 
    reactions_23 = calcul_reaction_aux_appuis_sous_charges_q(l=L, q=p1, M1=M23, M2=M32)
    R23, R32 = reactions_23['R1'], reactions_23['R2'] 
    reactions_34 = calcul_reaction_aux_appuis_sous_charges_q(l=L, q=p1, M1=M34, M2=M43)
    R34, R43 = reactions_34['R1'], reactions_34['R2'] 
    
    reactions_87 = calcul_reaction_aux_appuis_sous_charges_q(l=L, q=-p2, M1=M87, M2=M78)
    R87, R78 = reactions_87['R1'], reactions_87['R2'] 
    reactions_76 = calcul_reaction_aux_appuis_sous_charges_q(l=L, q=-p2, M1=M76, M2=M67)
    R76, R67 = reactions_76['R1'], reactions_76['R2'] 
    reactions_65 = calcul_reaction_aux_appuis_sous_charges_q(l=L, q=-p2, M1=M65, M2=M56)
    R65, R56 = reactions_65['R1'], reactions_65['R2'] 
    
    return {
        'M12' : round(M12,2),
        'M18' : round(M18,2),
        'M21' : round(M21,2),
        'M23' : round(M23,2),
        'M27' : round(M27,2),
        'M32' : round(M32,2),
        'M34' : round(M34,2),
        'M36' : round(M36,2),
        'M43' : round(M43,2),
        'M45' : round(M45,2),
        'M54' : round(M54,2),
        'M56' : round(M56,2),
        'M65' : round(M65,2),
        'M67' : round(M67,2),
        'M63' : round(M63,2),
        'M76' : round(M76,2),
        'M78' : round(M78,2),
        'M72' : round(M72,2),
        'M87' : round(M87,2),
        'M81' : round(M81,2),  
        'Mm_t_t1' : round(Mm_t_t1,2), 
        'Mm_t_t2' : round(Mm_t_t2,2),
        'Mm_t_t3' : round(Mm_t_t3,2),
        'Mmax_t_t1' : round(Mmax_t_t1,2), 
        'x_max_t_t1' : round(x_max_t_t1,3), 
        'Mmax_t_t2' : round(Mmax_t_t2,2),   
        'x_max_t_t2' : round(x_max_t_t2,3),  
        'Mmax_t' : round(Mmax_t,2),   
        'x_max_t' : round(x_max_t,3),  
        'Mm_pg' : round(Mm_pg,2), 
        'Mmax_pg': round(Mmax_pg,2),
        'x_max_pg': round(x_max_pg,3),
        'Mm_pd': round(Mm_pd,2),
        'Mmax_pd': round(Mmax_pd,2),
        'x_max_pd': round(x_max_pd,3),     
        'Mm_pi1' : round(Mm_pi1,2), 
        'Mm_pi2' : round(Mm_pi2,2), 
        'Mm_r_t1' : round(Mm_r_t1,2), 
        'Mm_r_t2' : round(Mm_r_t2,2),
        'Mm_r_t3' : round(Mm_r_t3,2),
        'Mmax_r_t1' : round(Mmax_r_t1,2), 
        'x_max_r_t1' : round(x_max_r_t1,3), 
        'Mmax_r_t2' : round(Mmax_r_t2,2),   
        'x_max_r_t2' : round(x_max_r_t2,3),
        'Mmax_r_t3' : round(Mmax_r_t3,2),   
        'x_max_r_t3' : round(x_max_r_t3,3),
        'Mmax_r' : round(Mmax_r,2),   
        'x_max_r' : round(x_max_r,3), 
        'V12': round(V12,2),
        'V21': round(V21,2),
        'V23': round(V23,2),
        'V32': round(V32,2),
        'V34': round(V34,2),
        'V43': round(V43,2),
        'V87': round(V87,2),
        'V78': round(V78,2),
        'V76': round(V76,2),
        'V67': round(V67,2),
        'V65': round(V65,2),
        'V56': round(V56,2),
        'V81': round(V81,2),
        'V18': round(V18,2),
        'V72': round(V72,2),
        'V27': round(V27,2),
        'V63': round(V63,2),
        'V36': round(V36,2),
        'V54': round(V54,2),
        'V45': round(V45,2),
        'R12': round(R12,2),
        'R21': round(R21,2),
        'R23': round(R23,2),
        'R32': round(R32,2),
        'R34': round(R34,2),
        'R43': round(R43,2),
        'R87': round(R87,2),
        'R78': round(R78,2),
        'R76': round(R76,2),
        'R67': round(R67,2),
        'R65': round(R65,2),
        'R56': round(R56,2),
        'p1': round(p1,2),
        'p2': round(p2,2),
        'q2': round(pt1,2),
        'q1': round(pt2,2) 
    }

def calcul_sollicitations_sous_charges_TS_3comp(et, er, ep, l, h, lr, a, phi, Hr):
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
        if 5.4 <= lr < 6 :
            q_TS = lambda z : 2 * p / ( (lr + 2 * z * math.tan(Phi_rad))*(2.2 + z * math.tan(Phi_rad))  )
        else:
            q_TS = lambda z : 2 * p / ( (6 + 2 * z * math.tan(Phi_rad))*(2.2 + z * math.tan(Phi_rad))  )
    elif len(chaussee['bandes']) == 3:
        p = alpha1 * chaussee['bandes'][0]['charges_concentrées'][0]['valeur'] + alpha_sup1 * chaussee['bandes'][1]['charges_concentrées'][0]['valeur'] \
              + alpha_sup1 * chaussee['bandes'][2]['charges_concentrées'][0]['valeur']
        q_TS = lambda z : 2 * p / ( (9 + 2 * z * math.tan(Phi_rad))*(2.2 + z * math.tan(Phi_rad))  )

    L = l + ep
    H = h + et/2 + er/2
    charges_sous_radier = 2*p / (lr * 3 * L)
    b = 1.2
    if L < 10 :
        if b <= 3*L:
            if a > 3*L - b :
                raise Exception(f"a ne doit pas depasser {3*L-b}")
            else:
                if a + b <= L :
                    moments_encastres_travee1_tablier = calcul_moments_encastres_sous_2P(a, b, p, L)
                    moments_encastres_travee2_tablier = {'M_1':0, 'M_2':0}
                    moments_encastres_travee3_tablier = {'M_1':0, 'M_2':0}
                elif 2*L >= a + b > L and a < L :
                    moments_encastres_travee1_tablier = calcul_moments_encastres_sous_P(a, p, l=L)
                    moments_encastres_travee2_tablier = calcul_moments_encastres_sous_P(a = a + b - L, p=p, l=L)
                    moments_encastres_travee3_tablier = {'M_1':0, 'M_2':0}
                elif 2*L >= a + b > L and 2*L > a >= L :
                    moments_encastres_travee1_tablier = {'M_1':0, 'M_2':0}
                    moments_encastres_travee2_tablier = calcul_moments_encastres_sous_2P(a = a - L, b = b, p = p, l = L)
                    moments_encastres_travee3_tablier = {'M_1':0, 'M_2':0}    
                elif 3*L > a + b > 2*L and 2*L > a >= L :
                    moments_encastres_travee1_tablier = {'M_1':0, 'M_2':0}
                    moments_encastres_travee2_tablier = calcul_moments_encastres_sous_P(a-L, p, l=L)
                    moments_encastres_travee3_tablier = calcul_moments_encastres_sous_P(a = a + b - 2*L, p=p, l=L)
                elif 3*L >= a + b > 2*L and a >= 2*L :
                    moments_encastres_travee1_tablier = {'M_1':0, 'M_2':0}
                    moments_encastres_travee2_tablier = {'M_1':0, 'M_2':0}
                    moments_encastres_travee3_tablier = calcul_moments_encastres_sous_2P(a = a - 2*L, b = b, p = p, l = L)
        else:
            if a > 3*L :
                raise Exception(f"a ne doit pas depasser {3*L}m")
            else:
                if a < L :
                    moments_encastres_travee1_tablier = calcul_moments_encastres_sous_P(a, 2*p, L)
                    moments_encastres_travee2_tablier = {'M_1':0, 'M_2':0}
                    moments_encastres_travee3_tablier = {'M_1':0, 'M_2':0}
                elif L <= a < 2*L :
                    moments_encastres_travee1_tablier = {'M_1':0, 'M_2':0}
                    moments_encastres_travee2_tablier = calcul_moments_encastres_sous_P(a-L, 2*p, L)
                    moments_encastres_travee3_tablier = {'M_1':0, 'M_2':0}
                elif 2*L <= a < 3*L:
                    moments_encastres_travee1_tablier = {'M_1':0, 'M_2':0}
                    moments_encastres_travee2_tablier = {'M_1':0, 'M_2':0}
                    moments_encastres_travee3_tablier = calcul_moments_encastres_sous_P(a-2*L, 2*p, L)
    else:
        if a > 3*L :
            raise Exception(f"a ne doit pas depasser {2*L}m")
        else:
            if a < L :
                moments_encastres_travee1_tablier = calcul_moments_encastres_sous_P(a, 2*p, L)
                moments_encastres_travee2_tablier = {'M_1':0, 'M_2':0}
                moments_encastres_travee3_tablier = {'M_1':0, 'M_2':0}
            elif L <= a < 2*L :
                moments_encastres_travee1_tablier = {'M_1':0, 'M_2':0}
                moments_encastres_travee2_tablier = calcul_moments_encastres_sous_P(a-L, 2*p, L)
                moments_encastres_travee3_tablier = {'M_1':0, 'M_2':0}
            elif 2*L <= a < 3*L:
                moments_encastres_travee1_tablier = {'M_1':0, 'M_2':0}
                moments_encastres_travee2_tablier = {'M_1':0, 'M_2':0}
                moments_encastres_travee3_tablier = calcul_moments_encastres_sous_P(a-2*L, 2*p, L)
    
    
    q1 = q_TS(z= Hr + h + et/2 + er/2)
    q2 = q_TS(z=Hr + et/2)
    moments_encastres_piedroit_gauche = calcul_moments_encastres_sous_q1_q2(q1 = q1, q2 = q2, l = h + et/2 + er/2)
    m81, m18 = moments_encastres_piedroit_gauche['M_1'], moments_encastres_piedroit_gauche['M_2']
    moments_encastres_piedroit_droit = calcul_moments_encastres_sous_q1_q2(q1 = -q1, q2 = -q2, l = h + et/2 + er/2)
    m54, m45 = moments_encastres_piedroit_droit['M_1'], moments_encastres_piedroit_droit['M_2']
    
    moments_encastres_travee1_radier =  calcul_moments_encastres_sous_q(-charges_sous_radier,L)
    moments_encastres_travee2_radier =  calcul_moments_encastres_sous_q(-charges_sous_radier,L)
    moments_encastres_travee3_radier =  calcul_moments_encastres_sous_q(-charges_sous_radier,L)
    
    m12, m21 = moments_encastres_travee1_tablier['M_1'], moments_encastres_travee1_tablier['M_2']
    m23, m32 = moments_encastres_travee2_tablier['M_1'], moments_encastres_travee2_tablier['M_2']
    m34, m43 = moments_encastres_travee3_tablier['M_1'], moments_encastres_travee3_tablier['M_2']
    m87, m78 = moments_encastres_travee1_radier['M_1'], moments_encastres_travee1_radier['M_2']
    m76, m67 = moments_encastres_travee2_radier['M_1'], moments_encastres_travee2_radier['M_2']
    m65, m56 = moments_encastres_travee3_radier['M_1'], moments_encastres_travee3_radier['M_2']
    
    m27, m72, m36, m63 = 0, 0, 0, 0
    
    moments_encastres = {
        'm12': m12,
        'm18': m18,
        'm21': m21,
        'm23': m23,
        'm27': m27,
        'm32': m32,
        'm34': m34,
        'm36': m36,
        'm43': m43,
        'm45': m45,
        'm54': m54,
        'm56': m56,
        'm65': m65,
        'm67': m67,
        'm63': m63,
        'm76': m76,
        'm78': m78,
        'm72': m72,
        'm87': m87,
        'm81': m81,
    }

    moments_appuis = calcul_moments_appuis(moments_encastres, H = h + et/2 + er/2 , L = L, I1 = I1,I2 = I2,I3 = I3)
    M12 = moments_appuis['M12']
    M18 = moments_appuis['M18']
    M21 = moments_appuis['M21']
    M23 = moments_appuis['M23']
    M27 = moments_appuis['M27']
    M32 = moments_appuis['M32']
    M34 = moments_appuis['M34']
    M36 = moments_appuis['M36']
    M43 = moments_appuis['M43']
    M45 = moments_appuis['M45']
    M54 = moments_appuis['M54']
    M56 = moments_appuis['M56']
    M65 = moments_appuis['M65']
    M67 = moments_appuis['M67']
    M63 = moments_appuis['M63']
    M76 = moments_appuis['M76']
    M78 = moments_appuis['M78']
    M72 = moments_appuis['M72']
    M87 = moments_appuis['M87']
    M81 = moments_appuis['M81']   
    
    # Moments à mi portée de chaque travée du dalot
    Mm_pg = calcul_moment_en_travee_sous_charge_q1_q2(x=H/2, q1 = q1, q2 = q2, l = H, M1 = M81, M2=M18)
    moment_max_piedroit_gauche = calcul_moment_max_en_travee_sous_charge_q1_q2(q1 = q1, q2 = q2, l = H, M1 = M81, M2=M18)
    Mmax_pg, x_max_pg = moment_max_piedroit_gauche['Mmax'], moment_max_piedroit_gauche['x_max']
    Mm_pd = calcul_moment_en_travee_sous_charge_q1_q2(x=H/2, q1 = -q1, q2 = -q2, l = H, M1 = M54, M2=M45)
    moment_max_piedroit_droit = calcul_moment_max_en_travee_sous_charge_q1_q2(q1 = -q1, q2 = -q2, l = H, M1 = M54, M2=M45)
    Mmax_pd, x_max_pd = moment_max_piedroit_droit['Mmax'], moment_max_piedroit_droit['x_max']  
    Mm_pi1 = (M72 + M27)/2
    Mm_pi2 = (M63 + M36)/2
    Mmax_t, x_max_t, Mmax_r, x_max_r = 0, 0, 0, 0
    V12, V21, V23, V32, R12, R21, R23, R32 = 0, 0, 0, 0, 0, 0, 0, 0
    Vi1, Vi2 = 0, 0
    # Moments à mi-portée, moment max le long du tablier, efforts tranchants et reactions aux appuis
    if a + b <= L :
        Mm_t_t1 = calcul_moment_en_travee_sous_charges_2P(x=L/2, a=a , b=1.2 , l = L, p=p, M1=M12, M2=M21)
        V12 = calcul_effort_tranchant_sous_charge_2P(x=0, l=L, a=a, b=1.2, p=p, M1=M12, M2=M21)
        Vi1 = calcul_effort_tranchant_sous_charge_2P(x=a, l=L, a=a, b=1.2, p=p, M1=M12, M2=M21)
        Vi2 = calcul_effort_tranchant_sous_charge_2P(x=a+b, l=L, a=a, b=1.2, p=p, M1=M12, M2=M21)
        V21 = calcul_effort_tranchant_sous_charge_2P(x=L, l=L, a=a, b=1.2, p=p, M1=M12, M2=M21)
        reactions_12 = calcul_reaction_aux_appuis_sous_charges_2P(a=a, b=b, l=L, p=p, M1=M12, M2=M21)
        R12, R21 = reactions_12['R1'], reactions_12['R2'] 
        moment_max_travee1_tablier = calcul_moment_max_en_travee_sous_charges_2P(a=a , b=1.2 , l = L, p=p, M1=M12, M2=M21)
        Mmax_t_t1, x_max_t_t1 = moment_max_travee1_tablier['Mmax'], moment_max_travee1_tablier['x_max']
        
        Mm_t_t2 = (M23 + M32)/2
        V23 = calcul_effort_tranchant_dues_aux_moments(l,M1=M23,M2=M32)
        V32 = calcul_effort_tranchant_dues_aux_moments(l,M1=M23,M2=M32)
        reactions_23 = calcul_reactions_dues_aux_moments_aux_appuis(l,M1=M23,M2=M32) 
        R23 = reactions_23['R1'] 
        R32 = reactions_23['R2']
        moment_max_travee2_tablier = calcul_moment_max_en_travee_dues_aux_moments_aux_appuis(l = L, M1=M23, M2=M32)
        Mmax_t_t2, x_max_t_t2 = moment_max_travee2_tablier['Mmax'], moment_max_travee2_tablier['x_max']
        
        Mm_t_t3 = (M34 + M43)/2
        V34 = calcul_effort_tranchant_dues_aux_moments(l,M1=M34,M2=M43)
        V43 = calcul_effort_tranchant_dues_aux_moments(l,M1=M34,M2=M43)
        reactions_34 = calcul_reactions_dues_aux_moments_aux_appuis(l,M1=M34,M2=M43) 
        R34 = reactions_34['R1'] 
        R43 = reactions_34['R2']
        moment_max_travee3_tablier = calcul_moment_max_en_travee_dues_aux_moments_aux_appuis(l = L, M1=M34, M2=M43)
        Mmax_t_t3, x_max_t_t3 = moment_max_travee3_tablier['Mmax'], moment_max_travee3_tablier['x_max']
        
        Mmax_t = max(abs(Mmax_t_t1), abs(Mmax_t_t2), abs(Mmax_t_t3))
        if Mmax_t == abs(Mmax_t_t1):
            Mmax_t = Mmax_t_t1
            x_max_t = x_max_t_t1
        elif Mmax_t == abs(Mmax_t_t2):
            Mmax_t = Mmax_t_t2
            x_max_t = x_max_t_t2 + L
        else:
            Mmax_t = Mmax_t_t3
            x_max_t = x_max_t_t3 + 2*L
    # elif 2*L >= a + b > L and a < L :
    elif 2*L >= a + b > L and a < L :
        Mm_t_t1 = calcul_moment_en_travee_sous_charge_P(x=L/2, a=a, l = L, p=p, M1=M12, M2=M21)
        V12 = calcul_effort_tranchant_sous_charge_P(x=0, l=L, a=a, p=p, M1=M12, M2=M21)
        V21 = calcul_effort_tranchant_sous_charge_P(x=L, l=L, a=a, p=p, M1=M12, M2=M21)
        reactions_12 = calcul_reaction_aux_appuis_sous_charges_P(a=a, l=L, p=p, M1=M12, M2=M21)
        R12, R21 = reactions_12['R1'], reactions_12['R2'] 
        moment_max_travee1_tablier = calcul_moment_max_en_travee_sous_charge_P(a=a , l = L, p=p, M1=M12, M2=M21)
        Mmax_t_t1, x_max_t_t1 = moment_max_travee1_tablier['Mmax'], moment_max_travee1_tablier['x_max']
        
        Vi1 = calcul_effort_tranchant_sous_charge_P(x=a, l=L, a=a, p=p, M1=M12, M2=M21)
        Vi2 = calcul_effort_tranchant_sous_charge_P(x=a+b-L, l=L, a=a+b-L, p=p, M1=M23, M2=M32)
        
        Mm_t_t2 = calcul_moment_en_travee_sous_charge_P(x=L/2, a= a + b - L, l = L, p=p, M1=M23, M2=M32)
        V23 = calcul_effort_tranchant_sous_charge_P(x=0, l=L, a= a + b - L, p=p, M1=M23, M2=M32)
        V32 = calcul_effort_tranchant_sous_charge_P(x=L, l=L, a= a + b - L, p=p, M1=M23, M2=M32)
        reactions_23 = calcul_reaction_aux_appuis_sous_charges_P(a=a + b - L, l=L, p=p, M1=M23, M2=M32)
        R23, R32 = reactions_23['R1'], reactions_23['R2'] 
        moment_max_travee2_tablier = calcul_moment_max_en_travee_sous_charge_P(a=a + b - L , l = L, p=p, M1=M23, M2=M32)
        Mmax_t_t2, x_max_t_t2 = moment_max_travee2_tablier['Mmax'], moment_max_travee2_tablier['x_max']

        Mm_t_t3 = (M34 + M43)/2
        V34 = calcul_effort_tranchant_dues_aux_moments(l,M1=M34,M2=M43)
        V43 = calcul_effort_tranchant_dues_aux_moments(l,M1=M34,M2=M43)
        reactions_34 = calcul_reactions_dues_aux_moments_aux_appuis(l,M1=M34,M2=M43) 
        R34 = reactions_34['R1'] 
        R43 = reactions_34['R2']
        moment_max_travee3_tablier = calcul_moment_max_en_travee_dues_aux_moments_aux_appuis(l = L, M1=M34, M2=M43)
        Mmax_t_t3, x_max_t_t3 = moment_max_travee3_tablier['Mmax'], moment_max_travee3_tablier['x_max']
        
        Mmax_t = max(abs(Mmax_t_t1), abs(Mmax_t_t2), abs(Mmax_t_t3))
        if Mmax_t == abs(Mmax_t_t1):
            Mmax_t = Mmax_t_t1
            x_max_t = x_max_t_t1
        elif Mmax_t == abs(Mmax_t_t2):
            Mmax_t = Mmax_t_t2
            x_max_t = x_max_t_t2 + L
        else:
            Mmax_t = Mmax_t_t3
            x_max_t = x_max_t_t3 + 2*L
     
    # elif 2*L >= a + b > L and 2*L > a >= L :    
    elif 2*L >= a + b > L and 2*L > a >= L :
        Mm_t_t1 = (M12 + M21)/2
        V12 = calcul_effort_tranchant_dues_aux_moments(l=L, M1=M12, M2=M21)
        V21 = calcul_effort_tranchant_dues_aux_moments(l=L, M1=M12, M2=M21)
        reactions_12 = calcul_reactions_dues_aux_moments_aux_appuis(l=L, M1=M12, M2=M21)
        R12, R21 = reactions_12['R1'], reactions_12['R2'] 
        moment_max_travee1_tablier = calcul_moment_max_en_travee_dues_aux_moments_aux_appuis(l = L, M1=M12, M2=M21)
        Mmax_t_t1, x_max_t_t1 = moment_max_travee1_tablier['Mmax'], moment_max_travee1_tablier['x_max']
        
        Mm_t_t2 = calcul_moment_en_travee_sous_charges_2P(x=L/2, a= a - L , b=1.2 , l = L, p=p, M1=M23, M2=M32)
        V23 = calcul_effort_tranchant_sous_charge_2P(x=0, l=L, a= a - L, b=1.2, p=p, M1=M23, M2=M32)
        V32 = calcul_effort_tranchant_sous_charge_2P(x=L, l=L, a= a - L, b=1.2, p=p, M1=M23, M2=M32)
        reactions_23 = calcul_reaction_aux_appuis_sous_charges_2P(a=a-L, b=b, l=L, p=p, M1=M23, M2=M32)
        R23, R32 = reactions_23['R1'], reactions_23['R2'] 
        moment_max_travee2_tablier = calcul_moment_max_en_travee_sous_charges_2P(a = a - L , b=1.2 , l = L, p=p, M1=M23, M2=M32)
        Mmax_t_t2, x_max_t_t2 = moment_max_travee2_tablier['Mmax'], moment_max_travee2_tablier['x_max']
        
        Vi1 = calcul_effort_tranchant_sous_charge_2P(x=a-L, l=L, a=a-L, b=1.2, p=p, M1=M12, M2=M21)
        Vi2 = calcul_effort_tranchant_sous_charge_2P(x=a+b-L, l=L, a=a-L, b=1.2, p=p, M1=M12, M2=M21)
        
        Mm_t_t3 = (M34 + M43)/2
        V34 = calcul_effort_tranchant_dues_aux_moments(l,M1=M34,M2=M43)
        V43 = calcul_effort_tranchant_dues_aux_moments(l,M1=M34,M2=M43)
        reactions_34 = calcul_reactions_dues_aux_moments_aux_appuis(l,M1=M34,M2=M43) 
        R34 = reactions_34['R1'] 
        R43 = reactions_34['R2']
        moment_max_travee3_tablier = calcul_moment_max_en_travee_dues_aux_moments_aux_appuis(l = L, M1=M34, M2=M43)
        Mmax_t_t3, x_max_t_t3 = moment_max_travee3_tablier['Mmax'], moment_max_travee3_tablier['x_max']
        
        Mmax_t = max(abs(Mmax_t_t1), abs(Mmax_t_t2), abs(Mmax_t_t3))
        if Mmax_t == abs(Mmax_t_t1):
            Mmax_t = Mmax_t_t1
            x_max_t = x_max_t_t1
        elif Mmax_t == abs(Mmax_t_t2):
            Mmax_t = Mmax_t_t2
            x_max_t = x_max_t_t2 + L
        else:
            Mmax_t = Mmax_t_t3
            x_max_t = x_max_t_t3 + 2*L
    
    elif 3*L > a + b > 2*L and 2*L > a >= L :
        Mm_t_t1 = (M12 + M21)/2
        V12 = calcul_effort_tranchant_dues_aux_moments(l,M1=M12,M2=M21)
        V21 = calcul_effort_tranchant_dues_aux_moments(l,M1=M12,M2=M21)
        reactions_12 = calcul_reactions_dues_aux_moments_aux_appuis(l,M1=M12,M2=M21) 
        R12 = reactions_12['R1'] 
        R21 = reactions_12['R2']
        moment_max_travee1_tablier = calcul_moment_max_en_travee_dues_aux_moments_aux_appuis(l = L, M1=M12, M2=M21)
        Mmax_t_t1, x_max_t_t1 = moment_max_travee1_tablier['Mmax'], moment_max_travee1_tablier['x_max']
        
        Mm_t_t2 = calcul_moment_en_travee_sous_charge_P(x=L/2, a= a - L, l = L, p=p, M1=M23, M2=M32)
        V23 = calcul_effort_tranchant_sous_charge_P(x=0, l=L, a= a - L, p=p, M1=M23, M2=M32)
        V32 = calcul_effort_tranchant_sous_charge_P(x=L, l=L, a= a - L, p=p, M1=M23, M2=M32)
        reactions_23 = calcul_reaction_aux_appuis_sous_charges_P(a=a - L, l=L, p=p, M1=M23, M2=M32)
        R23, R32 = reactions_23['R1'], reactions_23['R2'] 
        moment_max_travee2_tablier = calcul_moment_max_en_travee_sous_charge_P(a=a-L , l = L, p=p, M1=M23, M2=M32)
        Mmax_t_t2, x_max_t_t2 = moment_max_travee2_tablier['Mmax'], moment_max_travee2_tablier['x_max']
        
        Vi1 = calcul_effort_tranchant_sous_charge_P(x=a-L, l=L, a=a, p=p, M1=M23, M2=M32)
        Vi2 = calcul_effort_tranchant_sous_charge_P(x=a+b-2*L, l=L, a=a+b-L, p=p, M1=M34, M2=M43)
        
        Mm_t_t3 = calcul_moment_en_travee_sous_charge_P(x=L/2, a= a + b - 2*L, l = L, p=p, M1=M34, M2=M43)
        V34 = calcul_effort_tranchant_sous_charge_P(x=0, l=L, a= a + b - 2*L, p=p, M1=M34, M2=M43)
        V43 = calcul_effort_tranchant_sous_charge_P(x=L, l=L, a= a + b - 2*L, p=p, M1=M34, M2=M43)
        reactions_34 = calcul_reaction_aux_appuis_sous_charges_P(a=a + b - 2*L, l=L, p=p, M1=M34, M2=M43)
        R34, R43 = reactions_34['R1'], reactions_34['R2'] 
        moment_max_travee3_tablier = calcul_moment_max_en_travee_sous_charge_P(a=a + b - 2*L , l = L, p=p, M1=M34, M2=M43)
        Mmax_t_t3, x_max_t_t3 = moment_max_travee3_tablier['Mmax'], moment_max_travee3_tablier['x_max']
        
        Mmax_t = max(abs(Mmax_t_t1), abs(Mmax_t_t2), abs(Mmax_t_t3))
        if Mmax_t == abs(Mmax_t_t1):
            Mmax_t = Mmax_t_t1
            x_max_t = x_max_t_t1
        elif Mmax_t == abs(Mmax_t_t2):
            Mmax_t = Mmax_t_t2
            x_max_t = x_max_t_t2 + L
        else:
            Mmax_t = Mmax_t_t3
            x_max_t = x_max_t_t3 + 2*L
       
    elif 3*L >= a + b > 2*L and a >= 2*L :
        Mm_t_t1 = (M12 + M21)/2
        V12 = calcul_effort_tranchant_dues_aux_moments(l,M1=M12,M2=M21)
        V21 = calcul_effort_tranchant_dues_aux_moments(l,M1=M12,M2=M21)
        reactions_12 = calcul_reactions_dues_aux_moments_aux_appuis(l,M1=M12,M2=M21) 
        R12 = reactions_12['R1'] 
        R21 = reactions_12['R2']
        moment_max_travee1_tablier = calcul_moment_max_en_travee_dues_aux_moments_aux_appuis(l = L, M1=M12, M2=M21)
        Mmax_t_t1, x_max_t_t1 = moment_max_travee1_tablier['Mmax'], moment_max_travee1_tablier['x_max']
        
        Mm_t_t2 = (M23 + M32)/2
        V23 = calcul_effort_tranchant_dues_aux_moments(l,M1=M23,M2=M32)
        V32 = calcul_effort_tranchant_dues_aux_moments(l,M1=M23,M2=M32)
        reactions_23 = calcul_reactions_dues_aux_moments_aux_appuis(l,M1=M23,M2=M32) 
        R23 = reactions_23['R1'] 
        R32 = reactions_23['R2']
        moment_max_travee2_tablier = calcul_moment_max_en_travee_dues_aux_moments_aux_appuis(l = L, M1=M23, M2=M32)
        Mmax_t_t2, x_max_t_t2 = moment_max_travee2_tablier['Mmax'], moment_max_travee2_tablier['x_max']
        
        Mm_t_t3 = calcul_moment_en_travee_sous_charges_2P(x=L/2, a= a -  2*L , b=1.2 , l = L, p=p, M1=M34, M2=M43)
        V34 = calcul_effort_tranchant_sous_charge_2P(x=0, l=L, a= a -  2*L, b=1.2, p=p, M1=M34, M2=M43)
        V43 = calcul_effort_tranchant_sous_charge_2P(x=L, l=L, a= a -  2*L, b=1.2, p=p, M1=M34, M2=M43)
        reactions_34 = calcul_reaction_aux_appuis_sous_charges_2P(a = a- 2*L, b=b, l=L, p=p, M1=M34, M2=M43)
        R34, R43 = reactions_34['R1'], reactions_34['R2'] 
        moment_max_travee3_tablier = calcul_moment_max_en_travee_sous_charges_2P(a = a - 2*L , b=1.2 , l = L, p=p, M1=M34, M2=M43)
        Mmax_t_t3, x_max_t_t3 = moment_max_travee2_tablier['Mmax'], moment_max_travee2_tablier['x_max']
        
        Vi1 = calcul_effort_tranchant_sous_charge_2P(x=a-2*L, l=L, a=a-2*L, b=1.2, p=p, M1=M12, M2=M21)
        Vi2 = calcul_effort_tranchant_sous_charge_2P(x=a+b-2*L, l=L, a=a-2*L, b=1.2, p=p, M1=M12, M2=M21)
         
        Mmax_t = max(abs(Mmax_t_t1), abs(Mmax_t_t2), abs(Mmax_t_t3))
        if Mmax_t == abs(Mmax_t_t1):
            Mmax_t = Mmax_t_t1
            x_max_t = x_max_t_t1
        elif Mmax_t == abs(Mmax_t_t2):
            Mmax_t = Mmax_t_t2
            x_max_t = x_max_t_t2 + L
        else:
            Mmax_t = Mmax_t_t3
            x_max_t = x_max_t_t3 + 2*L
        
    # Moments à mi-portée du radier, efforts tranchants et reactions aux appuis
    Mm_r_t1 = calcul_moment_en_travee_sous_charge_q(q = -charges_sous_radier, x=(L)/2, l = L, M1=M87, M2=M78 )
    V87 = calcul_effort_tranchant_sous_charge_q(x=0, l=L, q=-charges_sous_radier, M1=M87, M2=M78)
    V78 = calcul_effort_tranchant_sous_charge_q(x=L, l=L, q=-charges_sous_radier, M1=M87, M2=M78)
    reactions_87 = calcul_reaction_aux_appuis_sous_charges_q(l=L, q=-charges_sous_radier,M1=M87, M2=M78 )
    R87, R78 = reactions_87['R1'], reactions_87['R2']
    moment_max_travee1_radier = calcul_moment_max_en_travee_sous_charge_q(l=L, q = -charges_sous_radier, M1=M87, M2=M78)
    Mmax_r_t1 = moment_max_travee1_radier['Mmax']
    x_max_r_t1 = moment_max_travee1_radier['x_max']
    
    Mm_r_t2 = calcul_moment_en_travee_sous_charge_q(q = -charges_sous_radier, x=(L)/2, l = L, M1=M76, M2=M67 )  
    V76 = calcul_effort_tranchant_sous_charge_q(x=0, l=L, q=-charges_sous_radier, M1=M76, M2=M67)
    V67 = calcul_effort_tranchant_sous_charge_q(x=L, l=L, q=-charges_sous_radier, M1=M76, M2=M67)
    reactions_76 = calcul_reaction_aux_appuis_sous_charges_q(l=L, q=-charges_sous_radier,M1=M76, M2=M67 )
    R76, R67 = reactions_76['R1'], reactions_76['R2']
    moment_max_travee2_radier = calcul_moment_max_en_travee_sous_charge_q(l=L, q = -charges_sous_radier, M1=M76, M2=M67)
    Mmax_r_t2 = moment_max_travee2_radier['Mmax']
    x_max_r_t2 = moment_max_travee2_radier['x_max']
    
    Mm_r_t3 = calcul_moment_en_travee_sous_charge_q(q = -charges_sous_radier, x=(L)/2, l = L, M1=M65, M2=M56 )  
    V65 = calcul_effort_tranchant_sous_charge_q(x=0, l=L, q=-charges_sous_radier, M1=M65, M2=M56)
    V56 = calcul_effort_tranchant_sous_charge_q(x=L, l=L, q=-charges_sous_radier, M1=M65, M2=M56)
    reactions_65 = calcul_reaction_aux_appuis_sous_charges_q(l=L, q=-charges_sous_radier,M1=M65, M2=M56 )
    R65, R56 = reactions_65['R1'], reactions_65['R2']
    moment_max_travee3_radier = calcul_moment_max_en_travee_sous_charge_q(l=L, q = -charges_sous_radier, M1=M65, M2=M56)
    Mmax_r_t3 = moment_max_travee3_radier['Mmax']
    x_max_r_t3 = moment_max_travee3_radier['x_max']
    
    V81 = calcul_effort_tranchant_sous_charge_q1_q2(x=0,q1=q1,q2=q2, l=H, M1=M81, M2=M18) 
    V18 = calcul_effort_tranchant_sous_charge_q1_q2(x=H,q1=q1,q2=q2, l=H, M1=M81, M2=M18)
    V72 = calcul_effort_tranchant_dues_aux_moments(l=H, M1=M72, M2=M27)
    V27 = calcul_effort_tranchant_dues_aux_moments(l=H, M1=M72, M2=M27)
    V63 = calcul_effort_tranchant_dues_aux_moments(l=H, M1=M63, M2=M36)
    V36 = calcul_effort_tranchant_dues_aux_moments(l=H, M1=M63, M2=M36)
    V54 = calcul_effort_tranchant_dues_aux_moments(l=H, M1=M54, M2=M45)
    V45 = calcul_effort_tranchant_dues_aux_moments(l=H, M1=M54, M2=M45)
    
    Mmax_r = max(abs(Mmax_r_t1), abs(Mmax_r_t2), abs(Mmax_r_t3))
    if Mmax_r == abs(Mmax_r_t1):
        Mmax_r = Mmax_r_t1
        x_max_r = x_max_r_t1
    elif Mmax_r == abs(Mmax_r_t2):
        Mmax_r = Mmax_r_t2
        x_max_r = L + x_max_r_t2
    else:
        Mmax_r = Mmax_r_t3
        x_max_r = 2*L + x_max_r_t3
    
    return {
        'M12': round(M12,2), 
        'M18': round(M18,2), 
        'M21': round(M21,2), 
        'M23': round(M23,2), 
        'M27': round(M27,2), 
        'M32': round(M32,2), 
        'M36': round(M36,2), 
        'M34': round(M34,2), 
        'M43': round(M43,2), 
        'M45': round(M45,2), 
        'M54': round(M54,2), 
        'M56': round(M56,2), 
        'M65': round(M65,2), 
        'M63': round(M63,2), 
        'M67': round(M67,2), 
        'M76': round(M76,2), 
        'M72': round(M72,2), 
        'M78': round(M78,2), 
        'M87': round(M87,2), 
        'M81': round(M81,2),  
        'Mmax_t': round(Mmax_t,2),
        'x_max_t': round(x_max_t,3),
        'Mmax_r': round(Mmax_r,2),
        'x_max_r': round(x_max_r,3),
        'Mm_pg': round(Mm_pg,2),
        'Mmax_pg': round(Mmax_pg,2),
        'x_max_pg': round(x_max_pg,3),
        'Mm_pd': round(Mm_pd,2),
        'Mmax_pd': round(Mmax_pd,2),
        'x_max_pd': round(x_max_pd,3),
        'Mm_pi1':round(Mm_pi1,2),
        'Mm_pi2':round(Mm_pi2,2),
        'Mm_r_t1': round(Mm_r_t1,2),
        'Mmax_r_t1': round(Mmax_r_t1,2),
        'x_max_r_t1': round(x_max_r_t1,3),
        'Mm_r_t2': round(Mm_r_t2,2),
        'Mmax_r_t2': round(Mmax_r_t2,2),
        'x_max_r_t2': round(x_max_r_t2,3),
        'Mm_r_t3': round(Mm_r_t3,2),
        'Mmax_r_t3': round(Mmax_r_t3,2),
        'x_max_r_t3': round(x_max_r_t3,3),
        'Mm_t_t1': round(Mm_t_t1,2),
        'Mmax_t_t1': round(Mmax_t_t1,2),
        'x_max_t_t1': round(x_max_t_t1,3),
        'Mm_t_t2': round(Mm_t_t2,2),
        'Mmax_t_t2': round(Mmax_t_t2,2),
        'x_max_t_t2': round(x_max_t_t2,3),
        'Mm_t_t3': round(Mm_t_t3,2),
        'Mmax_t_t3': round(Mmax_t_t3,2),
        'x_max_t_t3': round(x_max_t_t3,3),
        'V12': round(V12,2),
        'V21': round(V21,2),
        'V23': round(V23,2),
        'V32': round(V32,2),
        'V34': round(V34,2),
        'V43': round(V43,2),
        'V87': round(V87,2),
        'V78': round(V78,2),
        'V76': round(V76,2),
        'V67': round(V67,2),
        'V65': round(V65,2),
        'V56': round(V56,2),
        'V81': round(V81,2),
        'V18': round(V18,2),
        'V72': round(V72,2),
        'V27': round(V27,2),
        'V63': round(V63,2),
        'V36': round(V36,2),
        'V54': round(V54,2),
        'V45': round(V45,2),
        'Vi1':round(Vi1,2), 
        'Vi2':round(Vi2,2), 
        'R12': round(R12,2),
        'R21': round(R21,2),
        'R23': round(R23,2),
        'R32': round(R32,2),
        'R34': round(R34,2),
        'R43': round(R43,2),
        'R87': round(R87,2),
        'R78': round(R78,2),
        'R76': round(R76,2),
        'R67': round(R67,2),
        'R65': round(R65,2),
        'R56': round(R56,2), 
        'a': round(a,4),
        'p1': round(p,2),
        'p2': round(charges_sous_radier,2),
        'q2': round(q2,2),
        'q1': round(q1,2) 
    }

def calcul_sollicitations_sous_charge_TS_3comp_avec_reaction_max_en_appui_extreme(et, er, ep, l, h, lr, phi, Hr):
    return calcul_sollicitations_sous_charges_TS_3comp(et, er, ep, l, h, lr,a =0, phi=phi, Hr=Hr)

def calcul_sollicitations_max_sous_charge_TS_3comp(et, er, ep, l, h, lr, phi, Hr):
    b = 1.2
    L = l + ep
    if L < 10 :
        if b <= 3*L:
            range_values = np.arange(0, 1.0 *(3*L - b), 0.02 * (3*L - b))
        else:
            range_values = np.arange(0, 3*L , 0.02 * (3*L))
    else:
        range_values = np.arange(0, 3*L, 0.02 * (3*L))
    
    moments_sous_Mmax_travee = { 'Mmax_t':0 }
    for a in range_values:
        sollicitations = calcul_sollicitations_sous_charges_TS_3comp(et, er, ep, l, h, lr, a, phi, Hr)
        if abs(sollicitations['Mmax_t']) > abs(moments_sous_Mmax_travee['Mmax_t']) :
            moments_sous_Mmax_travee = sollicitations
    
    return moments_sous_Mmax_travee

def calcul_sollicitations_sous_charge_TS_3comp_avec_reaction_max_en_appui_central(et, er, ep, l, h, lr, phi, Hr):
    L = l + ep
    return calcul_sollicitations_sous_charges_TS_3comp(et, er, ep, l, h, lr,a = L-1.2, phi=phi, Hr=Hr)

def calcul_sollicitations_sous_charges_UDL_3comp_1travee_chargee_config1(et, er, ep, l, h, lr, phi, Hr):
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
    I1 = (et * 1000)**3 * 1000 / 12
    I2 = (ep * 1000)**3 * 1000 / 12
    I3 = (er * 1000)**3 * 1000 / 12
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
    
    moments_encastres_piedroit_gauche = calcul_moments_encastres_sous_q1_q2(q1 = q1, q2 = q2, l = h + et/2 + er/2)
    m81, m18 = moments_encastres_piedroit_gauche['M_1'], moments_encastres_piedroit_gauche['M_2']
    moments_encastres_piedroit_droit = calcul_moments_encastres_sous_q1_q2(q1 = -q1, q2 = -q2, l = h + et/2 + er/2)
    m54, m45 = moments_encastres_piedroit_droit['M_1'], moments_encastres_piedroit_droit['M_2']
    
    moments_encastres_travee1_tablier =  calcul_moments_encastres_sous_q(p,L)
    moments_encastres_travee1_radier =  calcul_moments_encastres_sous_q(-p/3,L)
    moments_encastres_travee2_radier =  calcul_moments_encastres_sous_q(-p/3,L)
    moments_encastres_travee3_radier =  calcul_moments_encastres_sous_q(-p/3,L)

    
    m12, m21 = moments_encastres_travee1_tablier['M_1'], moments_encastres_travee1_tablier['M_2']
    m87, m78 = moments_encastres_travee1_radier['M_1'], moments_encastres_travee1_radier['M_2']
    m76, m67 = moments_encastres_travee2_radier['M_1'], moments_encastres_travee2_radier['M_2']
    m65, m56 = moments_encastres_travee3_radier['M_1'], moments_encastres_travee3_radier['M_2']
    
    m23, m32, m34, m43, m27, m72, m36, m63 = 0, 0, 0, 0, 0, 0, 0, 0
    
    moments_encastres = {
        'm12':m12,
        'm18':m18,
        'm21':m21,
        'm23':m23,
        'm27':m27,
        'm32':m32,
        'm34':m34,
        'm34':m36,
        'm43':m43,
        'm45':m45,
        'm54':m54,
        'm56':m56,
        'm65':m65,
        'm67':m67,
        'm63':m63,
        'm76':m76,
        'm72':m72,
        'm78':m78,
        'm87':m87,
        'm81':m81,
    }

    moments_appuis = calcul_moments_appuis(moments_encastres, H = h + et/2 + er/2 , L = L, I1 = I1,I2 = I2,I3 = I3)
    M12 = moments_appuis['M12']
    M18 = moments_appuis['M18']
    M21 = moments_appuis['M21']
    M23 = moments_appuis['M23']
    M27 = moments_appuis['M27']
    M32 = moments_appuis['M32']
    M34 = moments_appuis['M34']
    M36 = moments_appuis['M36']
    M43 = moments_appuis['M43']
    M45 = moments_appuis['M45']
    M54 = moments_appuis['M54']
    M56 = moments_appuis['M56']
    M65 = moments_appuis['M65']
    M67 = moments_appuis['M67']
    M63 = moments_appuis['M63']
    M76 = moments_appuis['M76']
    M78 = moments_appuis['M78']
    M72 = moments_appuis['M72']
    M87 = moments_appuis['M87']
    M81 = moments_appuis['M81']   
    
    # Moments à mi portée de chaque travée du dalot
            
    Mm_t_t1 = calcul_moment_en_travee_sous_charge_q(q = p, x=(L)/2, l = L, M1=M12, M2=M21)
    V12 = calcul_effort_tranchant_sous_charge_q(x=0, l=L, q=p, M1=M12, M2=M21)
    V21 = calcul_effort_tranchant_sous_charge_q(x=L, l=L, q=p, M1=M12, M2=M21)
    reactions_12 = calcul_reaction_aux_appuis_sous_charges_q(l=L, q=p, M1=M12, M2=M21)
    R12, R21 = reactions_12['R1'], reactions_12['R2'] 
    moment_max_travee1_tablier = calcul_moment_max_en_travee_sous_charge_q(l=L, q = p, M1=M12, M2=M21)
    Mmax_t_t1 = moment_max_travee1_tablier['Mmax']
    x_max_t_t1 = moment_max_travee1_tablier['x_max']

    Mm_t_t2 = calcul_moment_en_travee_dues_aux_moments_aux_appuis(x=(L)/2, l = L, M1=M23, M2=M32)
    V23 = calcul_effort_tranchant_dues_aux_moments(l=L, M1=M23, M2=M32)
    V32 = calcul_effort_tranchant_dues_aux_moments(l=L, M1=M23, M2=M32)
    reactions_23 = calcul_reactions_dues_aux_moments_aux_appuis(l=L, M1=M23, M2=M32)
    R23, R32 = reactions_23['R1'], reactions_23['R2'] 
    moment_max_travee2_tablier = calcul_moment_max_en_travee_dues_aux_moments_aux_appuis(l = L, M1=M23, M2=M32)
    Mmax_t_t2, x_max_t_t2 = moment_max_travee2_tablier['Mmax'], moment_max_travee2_tablier['x_max']
    
    Mm_t_t3 = calcul_moment_en_travee_dues_aux_moments_aux_appuis(x=(L)/2, l = L, M1=M34, M2=M43)
    V34 = calcul_effort_tranchant_dues_aux_moments(l=L, M1=M34, M2=M43)
    V43 = calcul_effort_tranchant_dues_aux_moments(l=L, M1=M34, M2=M43)
    reactions_34 = calcul_reactions_dues_aux_moments_aux_appuis(l=L, M1=M34, M2=M43)
    R34, R43 = reactions_34['R1'], reactions_34['R2'] 
    moment_max_travee3_tablier = calcul_moment_max_en_travee_dues_aux_moments_aux_appuis(l = L, M1=M34, M2=M43)
    Mmax_t_t3, x_max_t_t3 = moment_max_travee3_tablier['Mmax'], moment_max_travee3_tablier['x_max']
    
    Mmax_t = max(abs(Mmax_t_t1), abs(Mmax_t_t2), abs(Mmax_t_t3))
    if Mmax_t == abs(Mmax_t_t1):
        Mmax_t = Mmax_t_t1
        x_max_t = x_max_t_t1
    elif Mmax_t == abs(Mmax_t_t2):
        Mmax_t = Mmax_t_t2
        x_max_t = x_max_t_t2 + L
    else:
        Mmax_t = Mmax_t_t3
        x_max_t = x_max_t_t3 + 2*L
    
    Mm_pg = calcul_moment_en_travee_sous_charge_q1_q2(x=H/2, q1 = q1, q2 = q2, l =H, M1 = M81, M2=M18)
    moment_max_piedroit_gauche = calcul_moment_max_en_travee_sous_charge_q1_q2(q1 = q1, q2 = q2, l = H, M1 = M81, M2=M18)
    Mmax_pg, x_max_pg = moment_max_piedroit_gauche['Mmax'], moment_max_piedroit_gauche['x_max']
    Mm_pd = calcul_moment_en_travee_sous_charge_q1_q2(x=H/2, q1 = -q1, q2 = -q2, l = H, M1 = M54, M2=M45)
    moment_max_piedroit_droit = calcul_moment_max_en_travee_sous_charge_q1_q2(q1 = -q1, q2 = -q2, l = H, M1 = M54, M2=M45)
    Mmax_pd, x_max_pd = moment_max_piedroit_droit['Mmax'], moment_max_piedroit_droit['x_max']
    Mm_pi1 = (M72 + M27)/2
    Mm_pi2 = (M63 + M36)/2
    
    Mm_r_t1 = calcul_moment_en_travee_sous_charge_q(q = -p/3, x=(L)/2, l = L, M1=M87, M2=M78)
    V87 = calcul_effort_tranchant_sous_charge_q(x=0, l=L, q=-p/3, M1=M87, M2=M78)
    V78 = calcul_effort_tranchant_sous_charge_q(x=L, l=L, q=-p/3, M1=M87, M2=M78)
    reactions_87 = calcul_reaction_aux_appuis_sous_charges_q(l=L, q=-p/3,M1=M87, M2=M78 )
    R87, R78 = reactions_87['R1'], reactions_87['R2']
    moment_max_travee1_radier = calcul_moment_max_en_travee_sous_charge_q(q=-p/3 , l = L, M1=M87, M2=M78)
    Mmax_r_t1, x_max_r_t1 = moment_max_travee1_radier['Mmax'], moment_max_travee1_radier['x_max']
    
    
    Mm_r_t2 = calcul_moment_en_travee_sous_charge_q(q = -p/3, x=(L)/2, l = L, M1=M76, M2=M67)
    V76 = calcul_effort_tranchant_sous_charge_q(x=0, q=-p/3, l=L, M1=M76, M2=M67)
    V67 = calcul_effort_tranchant_sous_charge_q(x=L, q=-p/3, l=L, M1=M76, M2=M67)
    reactions_76 = calcul_reaction_aux_appuis_sous_charges_q(l=L,q=-p/3,M1=M76, M2=M67 )
    R76, R67 = reactions_76['R1'], reactions_76['R2']
    moment_max_travee2_radier = calcul_moment_max_en_travee_sous_charge_q(q=-p/3 , l = L, M1=M76, M2=M67)
    Mmax_r_t2, x_max_r_t2 = moment_max_travee2_radier['Mmax'], moment_max_travee2_radier['x_max']
    
    Mm_r_t3 = calcul_moment_en_travee_sous_charge_q(q = -p/3, x=(L)/2, l = L, M1=M65, M2=M56)
    V65 = calcul_effort_tranchant_sous_charge_q(x=0, q=-p/3, l=L, M1=M65, M2=M56)
    V56 = calcul_effort_tranchant_sous_charge_q(x=L, q=-p/3, l=L, M1=M65, M2=M56)
    reactions_65 = calcul_reaction_aux_appuis_sous_charges_q(l=L,q=-p/3,M1=M65, M2=M56 )
    R65, R56 = reactions_65['R1'], reactions_65['R2']
    moment_max_travee3_radier = calcul_moment_max_en_travee_sous_charge_q(q=-p/3 , l = L, M1=M65, M2=M56)
    Mmax_r_t3, x_max_r_t3 = moment_max_travee3_radier['Mmax'], moment_max_travee3_radier['x_max']

    V81 = calcul_effort_tranchant_sous_charge_q1_q2(x=0,q1=q1,q2=q2, l=H, M1=M81, M2=M18) 
    V18 = calcul_effort_tranchant_sous_charge_q1_q2(x=H,q1=q1,q2=q2, l=H, M1=M81, M2=M18)
    V72 = calcul_effort_tranchant_dues_aux_moments(l=H, M1=M72, M2=M27)
    V27 = calcul_effort_tranchant_dues_aux_moments(l=H, M1=M72, M2=M27)
    V63 = calcul_effort_tranchant_dues_aux_moments(l=H, M1=M63, M2=M36)
    V36 = calcul_effort_tranchant_dues_aux_moments(l=H, M1=M63, M2=M36)
    V54 = calcul_effort_tranchant_dues_aux_moments(l=H, M1=M54, M2=M45)
    V45 = calcul_effort_tranchant_dues_aux_moments(l=H, M1=M54, M2=M45)
    
    Mmax_r = max(abs(Mmax_r_t1), abs(Mmax_r_t2), abs(Mmax_r_t3))
    if Mmax_r == abs(Mmax_r_t1):
        Mmax_r = Mmax_r_t1
        x_max_r = x_max_r_t1
    elif Mmax_r == abs(Mmax_r_t2):
        Mmax_r = Mmax_r_t2
        x_max_r = x_max_r_t2 + L
    else:
        Mmax_r = Mmax_r_t3
        x_max_r = x_max_r_t3 + 2*L

    return {
        'M12' : round(M12,2),
        'M18' : round(M18,2),
        'M21' : round(M21,2),
        'M23' : round(M23,2),
        'M27' : round(M27,2),
        'M32' : round(M32,2),
        'M34' : round(M34,2),
        'M36' : round(M36,2),
        'M43' : round(M43,2),
        'M45' : round(M45,2),
        'M54' : round(M54,2),
        'M56' : round(M56,2),
        'M65' : round(M65,2),
        'M67' : round(M67,2),
        'M63' : round(M63,2),
        'M76' : round(M76,2),
        'M78' : round(M78,2),
        'M72' : round(M72,2),
        'M87' : round(M87,2),
        'M81' : round(M81,2),  
        'Mm_t_t1' : round(Mm_t_t1,2), 
        'Mm_t_t2' : round(Mm_t_t2,2),
        'Mm_t_t3' : round(Mm_t_t3,2),
        'Mmax_t_t1' : round(Mmax_t_t1,2), 
        'x_max_t_t1' : round(x_max_t_t1,3), 
        'Mmax_t_t2' : round(Mmax_t_t2,2),   
        'x_max_t_t2' : round(x_max_t_t2,3),  
        'Mmax_t' : round(Mmax_t,2),   
        'x_max_t' : round(x_max_t,3),  
        'Mm_pg' : round(Mm_pg,2), 
        'Mmax_pg': round(Mmax_pg,2),
        'x_max_pg': round(x_max_pg,3),
        'Mm_pd': round(Mm_pd,2),
        'Mmax_pd': round(Mmax_pd,2),
        'x_max_pd': round(x_max_pd,3),     
        'Mm_pi1' : round(Mm_pi1,2), 
        'Mm_pi2' : round(Mm_pi2,2), 
        'Mm_r_t1' : round(Mm_r_t1,2), 
        'Mm_r_t2' : round(Mm_r_t2,2),
        'Mm_r_t3' : round(Mm_r_t3,2),
        'Mmax_r_t1' : round(Mmax_r_t1,2), 
        'x_max_r_t1' : round(x_max_r_t1,3), 
        'Mmax_r_t2' : round(Mmax_r_t2,2),   
        'x_max_r_t2' : round(x_max_r_t2,3),
        'Mmax_r_t3' : round(Mmax_r_t3,2),   
        'x_max_r_t3' : round(x_max_r_t3,3),
        'Mmax_r' : round(Mmax_r,2),   
        'x_max_r' : round(x_max_r,3), 
        'V12': round(V12,2),
        'V21': round(V21,2),
        'V23': round(V23,2),
        'V32': round(V32,2),
        'V34': round(V34,2),
        'V43': round(V43,2),
        'V87': round(V87,2),
        'V78': round(V78,2),
        'V76': round(V76,2),
        'V67': round(V67,2),
        'V65': round(V65,2),
        'V56': round(V56,2),
        'V81': round(V81,2),
        'V18': round(V18,2),
        'V72': round(V72,2),
        'V27': round(V27,2),
        'V63': round(V63,2),
        'V36': round(V36,2),
        'V54': round(V54,2),
        'V45': round(V45,2),
        'R12': round(R12,2),
        'R21': round(R21,2),
        'R23': round(R23,2),
        'R32': round(R32,2),
        'R34': round(R34,2),
        'R43': round(R43,2),
        'R87': round(R87,2),
        'R78': round(R78,2),
        'R76': round(R76,2),
        'R67': round(R67,2),
        'R65': round(R65,2),
        'R56': round(R56,2),
        'p1': round(p,2),
        'p2': round(p/3,2),
        'q2': round(q2,2),
        'q1': round(q1,2)
    }
  
def calcul_sollicitations_sous_charges_UDL_3comp_1travee_chargee_config2(et, er, ep, l, h, lr, phi, Hr):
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
    I1 = (et * 1000)**3 * 1000 / 12
    I2 = (ep * 1000)**3 * 1000 / 12
    I3 = (er * 1000)**3 * 1000 / 12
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
    
    moments_encastres_piedroit_gauche = calcul_moments_encastres_sous_q1_q2(q1 = q1, q2 = q2, l = h + et/2 + er/2)
    m81, m18 = moments_encastres_piedroit_gauche['M_1'], moments_encastres_piedroit_gauche['M_2']
    moments_encastres_piedroit_droit = calcul_moments_encastres_sous_q1_q2(q1 = -q1, q2 = -q2, l = h + et/2 + er/2)
    m54, m45 = moments_encastres_piedroit_droit['M_1'], moments_encastres_piedroit_droit['M_2']
    
    moments_encastres_travee2_tablier =  calcul_moments_encastres_sous_q(p,L)
    moments_encastres_travee1_radier =  calcul_moments_encastres_sous_q(-p/3,L)
    moments_encastres_travee2_radier =  calcul_moments_encastres_sous_q(-p/3,L)
    moments_encastres_travee3_radier =  calcul_moments_encastres_sous_q(-p/3,L)

    
    m23, m32 = moments_encastres_travee2_tablier['M_1'], moments_encastres_travee2_tablier['M_2']
    m87, m78 = moments_encastres_travee1_radier['M_1'], moments_encastres_travee1_radier['M_2']
    m76, m67 = moments_encastres_travee2_radier['M_1'], moments_encastres_travee2_radier['M_2']
    m65, m56 = moments_encastres_travee3_radier['M_1'], moments_encastres_travee3_radier['M_2']
    
    m12, m21, m34, m43, m27, m72, m36, m63 = 0, 0, 0, 0, 0, 0, 0, 0
    
    moments_encastres = {
        'm12':m12,
        'm18':m18,
        'm21':m21,
        'm23':m23,
        'm27':m27,
        'm32':m32,
        'm34':m34,
        'm34':m36,
        'm43':m43,
        'm45':m45,
        'm54':m54,
        'm56':m56,
        'm65':m65,
        'm67':m67,
        'm63':m63,
        'm76':m76,
        'm72':m72,
        'm78':m78,
        'm87':m87,
        'm81':m81,
    }

    moments_appuis = calcul_moments_appuis(moments_encastres, H = h + et/2 + er/2 , L = L, I1 = I1,I2 = I2,I3 = I3)
    M12 = moments_appuis['M12']
    M18 = moments_appuis['M18']
    M21 = moments_appuis['M21']
    M23 = moments_appuis['M23']
    M27 = moments_appuis['M27']
    M32 = moments_appuis['M32']
    M34 = moments_appuis['M34']
    M36 = moments_appuis['M36']
    M43 = moments_appuis['M43']
    M45 = moments_appuis['M45']
    M54 = moments_appuis['M54']
    M56 = moments_appuis['M56']
    M65 = moments_appuis['M65']
    M67 = moments_appuis['M67']
    M63 = moments_appuis['M63']
    M76 = moments_appuis['M76']
    M78 = moments_appuis['M78']
    M72 = moments_appuis['M72']
    M87 = moments_appuis['M87']
    M81 = moments_appuis['M81']   
    
    # Moments à mi portée de chaque travée du dalot
    Mm_t_t1 = calcul_moment_en_travee_dues_aux_moments_aux_appuis(x=(L)/2, l = L, M1=M12, M2=M21)
    V12 = calcul_effort_tranchant_dues_aux_moments(l=L, M1=M12, M2=M21)
    V21 = calcul_effort_tranchant_dues_aux_moments(l=L, M1=M12, M2=M21)
    reactions_12 = calcul_reactions_dues_aux_moments_aux_appuis(l=L, M1=M12, M2=M21)
    R12, R21 = reactions_12['R1'], reactions_12['R2'] 
    moment_max_travee1_tablier = calcul_moment_max_en_travee_dues_aux_moments_aux_appuis(l = L,  M1=M12, M2=M21)
    Mmax_t_t1, x_max_t_t1 = moment_max_travee1_tablier['Mmax'], moment_max_travee1_tablier['x_max']
            
    Mm_t_t2 = calcul_moment_en_travee_sous_charge_q(q = p, x=(L)/2, l = L, M1=M23, M2=M32)
    V23 = calcul_effort_tranchant_sous_charge_q(x=0, l=L, q=p, M1=M23, M2=M32)
    V32 = calcul_effort_tranchant_sous_charge_q(x=L, l=L, q=p, M1=M23, M2=M32)
    reactions_23 = calcul_reaction_aux_appuis_sous_charges_q(l=L, q=p, M1=M23, M2=M32)
    R23, R32 = reactions_23['R1'], reactions_23['R2'] 
    moment_max_travee2_tablier = calcul_moment_max_en_travee_sous_charge_q(l=L, q = p, M1=M23, M2=M32)
    Mmax_t_t2 = moment_max_travee2_tablier['Mmax']
    x_max_t_t2 = moment_max_travee2_tablier['x_max']
    
    Mm_t_t3 = calcul_moment_en_travee_dues_aux_moments_aux_appuis(x=(L)/2, l = L, M1=M34, M2=M43)
    V34 = calcul_effort_tranchant_dues_aux_moments(l=L, M1=M34, M2=M43)
    V43 = calcul_effort_tranchant_dues_aux_moments(l=L, M1=M34, M2=M43)
    reactions_34 = calcul_reactions_dues_aux_moments_aux_appuis(l=L, M1=M34, M2=M43)
    R34, R43 = reactions_34['R1'], reactions_34['R2'] 
    moment_max_travee3_tablier = calcul_moment_max_en_travee_dues_aux_moments_aux_appuis(l = L, M1=M34, M2=M43)
    Mmax_t_t3, x_max_t_t3 = moment_max_travee3_tablier['Mmax'], moment_max_travee3_tablier['x_max']
    
    Mmax_t = max(abs(Mmax_t_t1), abs(Mmax_t_t2), abs(Mmax_t_t3))
    if Mmax_t == abs(Mmax_t_t1):
        Mmax_t = Mmax_t_t1
        x_max_t = x_max_t_t1
    elif Mmax_t == abs(Mmax_t_t2):
        Mmax_t = Mmax_t_t2
        x_max_t = x_max_t_t2 + L
    else:
        Mmax_t = Mmax_t_t3
        x_max_t = x_max_t_t3 + 2*L
    
    Mm_pg = calcul_moment_en_travee_sous_charge_q1_q2(x=H/2, q1 = q1, q2 = q2, l = H, M1 = M81, M2=M18)
    moment_max_piedroit_gauche = calcul_moment_max_en_travee_sous_charge_q1_q2(q1 = q1, q2 = q2, l = H, M1 = M81, M2=M18)
    Mmax_pg, x_max_pg = moment_max_piedroit_gauche['Mmax'], moment_max_piedroit_gauche['x_max']
    Mm_pd = calcul_moment_en_travee_sous_charge_q1_q2(x=H/2, q1 = -q1, q2 = -q2, l = H, M1 = M54, M2=M45)
    moment_max_piedroit_droit = calcul_moment_max_en_travee_sous_charge_q1_q2(q1 = -q1, q2 = -q2, l = H, M1 = M54, M2=M45)
    Mmax_pd, x_max_pd = moment_max_piedroit_droit['Mmax'], moment_max_piedroit_droit['x_max']
    Mm_pi1 = (M72 + M27)/2
    Mm_pi2 = (M63 + M36)/2
    
    Mm_r_t1 = calcul_moment_en_travee_sous_charge_q(q = -p/3, x=(L)/2, l = L, M1=M87, M2=M78)
    V87 = calcul_effort_tranchant_sous_charge_q(x=0, l=L, q=-p/3, M1=M87, M2=M78)
    V78 = calcul_effort_tranchant_sous_charge_q(x=L, l=L, q=-p/3, M1=M87, M2=M78)
    reactions_87 = calcul_reaction_aux_appuis_sous_charges_q(l=L, q=-p/3,M1=M87, M2=M78 )
    R87, R78 = reactions_87['R1'], reactions_87['R2']
    moment_max_travee1_radier = calcul_moment_max_en_travee_sous_charge_q(q=-p/3 , l = L, M1=M87, M2=M78)
    Mmax_r_t1, x_max_r_t1 = moment_max_travee1_radier['Mmax'], moment_max_travee1_radier['x_max']
    
    
    Mm_r_t2 = calcul_moment_en_travee_sous_charge_q(q = -p/3, x=(L)/2, l = L, M1=M76, M2=M67)
    V76 = calcul_effort_tranchant_sous_charge_q(x=0, q=-p/3, l=L, M1=M76, M2=M67)
    V67 = calcul_effort_tranchant_sous_charge_q(x=L, q=-p/3, l=L, M1=M76, M2=M67)
    reactions_76 = calcul_reaction_aux_appuis_sous_charges_q(l=L,q=-p/3,M1=M76, M2=M67 )
    R76, R67 = reactions_76['R1'], reactions_76['R2']
    moment_max_travee2_radier = calcul_moment_max_en_travee_sous_charge_q(q=-p/3 , l = L, M1=M76, M2=M67)
    Mmax_r_t2, x_max_r_t2 = moment_max_travee2_radier['Mmax'], moment_max_travee2_radier['x_max']
    
    Mm_r_t3 = calcul_moment_en_travee_sous_charge_q(q = -p/3, x=(L)/2, l = L, M1=M65, M2=M56)
    V65 = calcul_effort_tranchant_sous_charge_q(x=0, q=-p/3, l=L, M1=M65, M2=M56)
    V56 = calcul_effort_tranchant_sous_charge_q(x=L, q=-p/3, l=L, M1=M65, M2=M56)
    reactions_65 = calcul_reaction_aux_appuis_sous_charges_q(l=L,q=-p/3,M1=M65, M2=M56 )
    R65, R56 = reactions_65['R1'], reactions_65['R2']
    moment_max_travee3_radier = calcul_moment_max_en_travee_sous_charge_q(q=-p/3 , l = L, M1=M65, M2=M56)
    Mmax_r_t3, x_max_r_t3 = moment_max_travee3_radier['Mmax'], moment_max_travee3_radier['x_max']

    V81 = calcul_effort_tranchant_sous_charge_q1_q2(x=0,q1=q1,q2=q2, l=H, M1=M81, M2=M18) 
    V18 = calcul_effort_tranchant_sous_charge_q1_q2(x=H,q1=q1,q2=q2, l=H, M1=M81, M2=M18)
    V72 = calcul_effort_tranchant_dues_aux_moments(l=H, M1=M72, M2=M27)
    V27 = calcul_effort_tranchant_dues_aux_moments(l=H, M1=M72, M2=M27)
    V63 = calcul_effort_tranchant_dues_aux_moments(l=H, M1=M63, M2=M36)
    V36 = calcul_effort_tranchant_dues_aux_moments(l=H, M1=M63, M2=M36)
    V54 = calcul_effort_tranchant_dues_aux_moments(l=H, M1=M54, M2=M45)
    V45 = calcul_effort_tranchant_dues_aux_moments(l=H, M1=M54, M2=M45)
    
    Mmax_r = max(abs(Mmax_r_t1), abs(Mmax_r_t2), abs(Mmax_r_t3))
    if Mmax_r == abs(Mmax_r_t1):
        Mmax_r = Mmax_r_t1
        x_max_r = x_max_r_t1
    elif Mmax_r == abs(Mmax_r_t2):
        Mmax_r = Mmax_r_t2
        x_max_r = x_max_r_t2 + L
    else:
        Mmax_r = Mmax_r_t3
        x_max_r = x_max_r_t3 + 2*L

    return {
        'M12' : round(M12,2),
        'M18' : round(M18,2),
        'M21' : round(M21,2),
        'M23' : round(M23,2),
        'M27' : round(M27,2),
        'M32' : round(M32,2),
        'M34' : round(M34,2),
        'M36' : round(M36,2),
        'M43' : round(M43,2),
        'M45' : round(M45,2),
        'M54' : round(M54,2),
        'M56' : round(M56,2),
        'M65' : round(M65,2),
        'M67' : round(M67,2),
        'M63' : round(M63,2),
        'M76' : round(M76,2),
        'M78' : round(M78,2),
        'M72' : round(M72,2),
        'M87' : round(M87,2),
        'M81' : round(M81,2),  
        'Mm_t_t1' : round(Mm_t_t1,2), 
        'Mm_t_t2' : round(Mm_t_t2,2),
        'Mm_t_t3' : round(Mm_t_t3,2),
        'Mmax_t_t1' : round(Mmax_t_t1,2), 
        'x_max_t_t1' : round(x_max_t_t1,3), 
        'Mmax_t_t2' : round(Mmax_t_t2,2),   
        'x_max_t_t2' : round(x_max_t_t2,3),  
        'Mmax_t' : round(Mmax_t,2),   
        'x_max_t' : round(x_max_t,3),  
        'Mm_pg' : round(Mm_pg,2), 
        'Mmax_pg': round(Mmax_pg,2),
        'x_max_pg': round(x_max_pg,3),
        'Mm_pd': round(Mm_pd,2),
        'Mmax_pd': round(Mmax_pd,2),
        'x_max_pd': round(x_max_pd,3),     
        'Mm_pi1' : round(Mm_pi1,2), 
        'Mm_pi2' : round(Mm_pi2,2), 
        'Mm_r_t1' : round(Mm_r_t1,2), 
        'Mm_r_t2' : round(Mm_r_t2,2),
        'Mm_r_t3' : round(Mm_r_t3,2),
        'Mmax_r_t1' : round(Mmax_r_t1,2), 
        'x_max_r_t1' : round(x_max_r_t1,3), 
        'Mmax_r_t2' : round(Mmax_r_t2,2),   
        'x_max_r_t2' : round(x_max_r_t2,3),
        'Mmax_r_t3' : round(Mmax_r_t3,2),   
        'x_max_r_t3' : round(x_max_r_t3,3),
        'Mmax_r' : round(Mmax_r,2),   
        'x_max_r' : round(x_max_r,3), 
        'V12': round(V12,2),
        'V21': round(V21,2),
        'V23': round(V23,2),
        'V32': round(V32,2),
        'V34': round(V34,2),
        'V43': round(V43,2),
        'V87': round(V87,2),
        'V78': round(V78,2),
        'V76': round(V76,2),
        'V67': round(V67,2),
        'V65': round(V65,2),
        'V56': round(V56,2),
        'V81': round(V81,2),
        'V18': round(V18,2),
        'V72': round(V72,2),
        'V27': round(V27,2),
        'V63': round(V63,2),
        'V36': round(V36,2),
        'V54': round(V54,2),
        'V45': round(V45,2),
        'R12': round(R12,2),
        'R21': round(R21,2),
        'R23': round(R23,2),
        'R32': round(R32,2),
        'R34': round(R34,2),
        'R43': round(R43,2),
        'R87': round(R87,2),
        'R78': round(R78,2),
        'R76': round(R76,2),
        'R67': round(R67,2),
        'R65': round(R65,2),
        'R56': round(R56,2),
        'p1': round(p,2),
        'p2': round(p/3,2),
        'q2': round(q2,2),
        'q1': round(q1,2)
    }
  
def calcul_sollicitations_sous_charges_UDL_3comp_2travee_chargees_config1(et, er, ep, l, h, lr, phi, Hr):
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
    I1 = (et * 1000)**3 * 1000 / 12
    I2 = (ep * 1000)**3 * 1000 / 12
    I3 = (er * 1000)**3 * 1000 / 12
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
    
    moments_encastres_piedroit_gauche = calcul_moments_encastres_sous_q1_q2(q1 = q1, q2 = q2, l = h + et/2 + er/2)
    m81, m18 = moments_encastres_piedroit_gauche['M_1'], moments_encastres_piedroit_gauche['M_2']
    moments_encastres_piedroit_droit = calcul_moments_encastres_sous_q1_q2(q1 = -q1, q2 = -q2, l = h + et/2 + er/2)
    m54, m45 = moments_encastres_piedroit_droit['M_1'], moments_encastres_piedroit_droit['M_2']
    
    moments_encastres_travee1_tablier =  calcul_moments_encastres_sous_q(p,L)
    moments_encastres_travee2_tablier =  calcul_moments_encastres_sous_q(p,L)
    moments_encastres_travee1_radier =  calcul_moments_encastres_sous_q(-2*p/3,L)
    moments_encastres_travee2_radier =  calcul_moments_encastres_sous_q(-2*p/3,L)
    moments_encastres_travee3_radier =  calcul_moments_encastres_sous_q(-2*p/3,L)

    
    m12, m21 = moments_encastres_travee1_tablier['M_1'], moments_encastres_travee1_tablier['M_2']
    m23, m32 = moments_encastres_travee2_tablier['M_1'], moments_encastres_travee2_tablier['M_2']
    m87, m78 = moments_encastres_travee1_radier['M_1'], moments_encastres_travee1_radier['M_2']
    m76, m67 = moments_encastres_travee2_radier['M_1'], moments_encastres_travee2_radier['M_2']
    m65, m56 = moments_encastres_travee3_radier['M_1'], moments_encastres_travee3_radier['M_2']
    
    m34, m43, m27, m72, m36, m63 = 0, 0, 0, 0, 0, 0
    
    moments_encastres = {
        'm12':m12,
        'm18':m18,
        'm21':m21,
        'm23':m23,
        'm27':m27,
        'm32':m32,
        'm34':m34,
        'm34':m36,
        'm43':m43,
        'm45':m45,
        'm54':m54,
        'm56':m56,
        'm65':m65,
        'm67':m67,
        'm63':m63,
        'm76':m76,
        'm72':m72,
        'm78':m78,
        'm87':m87,
        'm81':m81,
    }

    moments_appuis = calcul_moments_appuis(moments_encastres, H = h + et/2 + er/2 , L = L, I1 = I1,I2 = I2,I3 = I3)
    M12 = moments_appuis['M12']
    M18 = moments_appuis['M18']
    M21 = moments_appuis['M21']
    M23 = moments_appuis['M23']
    M27 = moments_appuis['M27']
    M32 = moments_appuis['M32']
    M34 = moments_appuis['M34']
    M36 = moments_appuis['M36']
    M43 = moments_appuis['M43']
    M45 = moments_appuis['M45']
    M54 = moments_appuis['M54']
    M56 = moments_appuis['M56']
    M65 = moments_appuis['M65']
    M67 = moments_appuis['M67']
    M63 = moments_appuis['M63']
    M76 = moments_appuis['M76']
    M78 = moments_appuis['M78']
    M72 = moments_appuis['M72']
    M87 = moments_appuis['M87']
    M81 = moments_appuis['M81']   
    
    # Moments à mi portée de chaque travée du dalot
    Mm_t_t1 = calcul_moment_en_travee_sous_charge_q(q=p, x=(L)/2, l = L, M1=M12, M2=M21)
    V12 = calcul_effort_tranchant_sous_charge_q(x=0, l=L, q= p, M1=M12, M2=M21)
    V21 = calcul_effort_tranchant_sous_charge_q(x=L, l=L, q= p, M1=M12, M2=M21)
    reactions_12 = calcul_reaction_aux_appuis_sous_charges_q(l=L, q=p, M1=M12, M2=M21)
    R12, R21 = reactions_12['R1'], reactions_12['R2'] 
    moment_max_travee1_tablier = calcul_moment_max_en_travee_sous_charge_q(l = L, q=p, M1=M12, M2=M21)
    Mmax_t_t1, x_max_t_t1 = moment_max_travee1_tablier['Mmax'], moment_max_travee1_tablier['x_max']
            
    Mm_t_t2 = calcul_moment_en_travee_sous_charge_q(q = p, x=(L)/2, l = L, M1=M23, M2=M32)
    V23 = calcul_effort_tranchant_sous_charge_q(x=0, l=L, q=p, M1=M23, M2=M32)
    V32 = calcul_effort_tranchant_sous_charge_q(x=L, l=L, q=p, M1=M23, M2=M32)
    reactions_23 = calcul_reaction_aux_appuis_sous_charges_q(l=L, q=p, M1=M23, M2=M32)
    R23, R32 = reactions_23['R1'], reactions_23['R2'] 
    moment_max_travee2_tablier = calcul_moment_max_en_travee_sous_charge_q(l=L, q = p, M1=M23, M2=M32)
    Mmax_t_t2 = moment_max_travee2_tablier['Mmax']
    x_max_t_t2 = moment_max_travee2_tablier['x_max']
    
    Mm_t_t3 = calcul_moment_en_travee_dues_aux_moments_aux_appuis(x=(L)/2, l = L, M1=M34, M2=M43)
    V34 = calcul_effort_tranchant_dues_aux_moments(l=L, M1=M34, M2=M43)
    V43 = calcul_effort_tranchant_dues_aux_moments(l=L, M1=M34, M2=M43)
    reactions_34 = calcul_reactions_dues_aux_moments_aux_appuis(l=L, M1=M34, M2=M43)
    R34, R43 = reactions_34['R1'], reactions_34['R2'] 
    moment_max_travee3_tablier = calcul_moment_max_en_travee_dues_aux_moments_aux_appuis(l = L, M1=M34, M2=M43)
    Mmax_t_t3, x_max_t_t3 = moment_max_travee3_tablier['Mmax'], moment_max_travee3_tablier['x_max']
    
    Mmax_t = max(abs(Mmax_t_t1), abs(Mmax_t_t2), abs(Mmax_t_t3))
    if Mmax_t == abs(Mmax_t_t1):
        Mmax_t = Mmax_t_t1
        x_max_t = x_max_t_t1
    elif Mmax_t == abs(Mmax_t_t2):
        Mmax_t = Mmax_t_t2
        x_max_t = x_max_t_t2 + L
    else:
        Mmax_t = Mmax_t_t3
        x_max_t = x_max_t_t3 + 2*L
    
    Mm_pg = calcul_moment_en_travee_sous_charge_q1_q2(x=H/2, q1 = q1, q2 = q2, l = H, M1 = M81, M2=M18)
    moment_max_piedroit_gauche = calcul_moment_max_en_travee_sous_charge_q1_q2(q1 = q1, q2 = q2, l = H, M1 = M81, M2=M18)
    Mmax_pg, x_max_pg = moment_max_piedroit_gauche['Mmax'], moment_max_piedroit_gauche['x_max']
    Mm_pd = calcul_moment_en_travee_sous_charge_q1_q2(x=H/2, q1 = -q1, q2 = -q2, l = H, M1 = M54, M2=M45)
    moment_max_piedroit_droit = calcul_moment_max_en_travee_sous_charge_q1_q2(q1 = -q1, q2 = -q2, l = H, M1 = M54, M2=M45)
    Mmax_pd, x_max_pd = moment_max_piedroit_droit['Mmax'], moment_max_piedroit_droit['x_max']
    Mm_pi1 = (M72 + M27)/2
    Mm_pi2 = (M63 + M36)/2
    
    Mm_r_t1 = calcul_moment_en_travee_sous_charge_q(q = -2*p/3, x=(L)/2, l = L, M1=M87, M2=M78)
    V87 = calcul_effort_tranchant_sous_charge_q(x=0, l=L, q=-2*p/3, M1=M87, M2=M78)
    V78 = calcul_effort_tranchant_sous_charge_q(x=L, l=L, q=-2*p/3, M1=M87, M2=M78)
    reactions_87 = calcul_reaction_aux_appuis_sous_charges_q(l=L, q=-2*p/3,M1=M87, M2=M78 )
    R87, R78 = reactions_87['R1'], reactions_87['R2']
    moment_max_travee1_radier = calcul_moment_max_en_travee_sous_charge_q(q=-2*p/3 , l = L, M1=M87, M2=M78)
    Mmax_r_t1, x_max_r_t1 = moment_max_travee1_radier['Mmax'], moment_max_travee1_radier['x_max']
    
    
    Mm_r_t2 = calcul_moment_en_travee_sous_charge_q(q = -2*p/3, x=(L)/2, l = L, M1=M76, M2=M67)
    V76 = calcul_effort_tranchant_sous_charge_q(x=0, q=-2*p/3, l=L, M1=M76, M2=M67)
    V67 = calcul_effort_tranchant_sous_charge_q(x=L, q=-2*p/3, l=L, M1=M76, M2=M67)
    reactions_76 = calcul_reaction_aux_appuis_sous_charges_q(l=L,q=-2*p/3,M1=M76, M2=M67 )
    R76, R67 = reactions_76['R1'], reactions_76['R2']
    moment_max_travee2_radier = calcul_moment_max_en_travee_sous_charge_q(q=-2*p/3 , l = L, M1=M76, M2=M67)
    Mmax_r_t2, x_max_r_t2 = moment_max_travee2_radier['Mmax'], moment_max_travee2_radier['x_max']
    
    Mm_r_t3 = calcul_moment_en_travee_sous_charge_q(q = -2*p/3, x=(L)/2, l = L, M1=M65, M2=M56)
    V65 = calcul_effort_tranchant_sous_charge_q(x=0, q=-2*p/3, l=L, M1=M65, M2=M56)
    V56 = calcul_effort_tranchant_sous_charge_q(x=L, q=-2*p/3, l=L, M1=M65, M2=M56)
    reactions_65 = calcul_reaction_aux_appuis_sous_charges_q(l=L,q=-2*p/3,M1=M65, M2=M56 )
    R65, R56 = reactions_65['R1'], reactions_65['R2']
    moment_max_travee3_radier = calcul_moment_max_en_travee_sous_charge_q(q=-2*p/3 , l = L, M1=M65, M2=M56)
    Mmax_r_t3, x_max_r_t3 = moment_max_travee3_radier['Mmax'], moment_max_travee3_radier['x_max']

    V81 = calcul_effort_tranchant_sous_charge_q1_q2(x=0,q1=q1,q2=q2, l=H, M1=M81, M2=M18) 
    V18 = calcul_effort_tranchant_sous_charge_q1_q2(x=H,q1=q1,q2=q2, l=H, M1=M81, M2=M18)
    V72 = calcul_effort_tranchant_dues_aux_moments(l=H, M1=M72, M2=M27)
    V27 = calcul_effort_tranchant_dues_aux_moments(l=H, M1=M72, M2=M27)
    V63 = calcul_effort_tranchant_dues_aux_moments(l=H, M1=M63, M2=M36)
    V36 = calcul_effort_tranchant_dues_aux_moments(l=H, M1=M63, M2=M36)
    V54 = calcul_effort_tranchant_dues_aux_moments(l=H, M1=M54, M2=M45)
    V45 = calcul_effort_tranchant_dues_aux_moments(l=H, M1=M54, M2=M45)
    
    Mmax_r = max(abs(Mmax_r_t1), abs(Mmax_r_t2), abs(Mmax_r_t3))
    if Mmax_r == abs(Mmax_r_t1):
        Mmax_r = Mmax_r_t1
        x_max_r = x_max_r_t1
    elif Mmax_r == abs(Mmax_r_t2):
        Mmax_r = Mmax_r_t2
        x_max_r = x_max_r_t2 + L
    else:
        Mmax_r = Mmax_r_t3
        x_max_r = x_max_r_t3 + 2*L

    return {
        'M12' : round(M12,2),
        'M18' : round(M18,2),
        'M21' : round(M21,2),
        'M23' : round(M23,2),
        'M27' : round(M27,2),
        'M32' : round(M32,2),
        'M34' : round(M34,2),
        'M36' : round(M36,2),
        'M43' : round(M43,2),
        'M45' : round(M45,2),
        'M54' : round(M54,2),
        'M56' : round(M56,2),
        'M65' : round(M65,2),
        'M67' : round(M67,2),
        'M63' : round(M63,2),
        'M76' : round(M76,2),
        'M78' : round(M78,2),
        'M72' : round(M72,2),
        'M87' : round(M87,2),
        'M81' : round(M81,2),  
        'Mm_t_t1' : round(Mm_t_t1,2), 
        'Mm_t_t2' : round(Mm_t_t2,2),
        'Mm_t_t3' : round(Mm_t_t3,2),
        'Mmax_t_t1' : round(Mmax_t_t1,2), 
        'x_max_t_t1' : round(x_max_t_t1,3), 
        'Mmax_t_t2' : round(Mmax_t_t2,2),   
        'x_max_t_t2' : round(x_max_t_t2,3),  
        'Mmax_t' : round(Mmax_t,2),   
        'x_max_t' : round(x_max_t,3),  
        'Mm_pg' : round(Mm_pg,2), 
        'Mmax_pg': round(Mmax_pg,2),
        'x_max_pg': round(x_max_pg,3),
        'Mm_pd': round(Mm_pd,2),
        'Mmax_pd': round(Mmax_pd,2),
        'x_max_pd': round(x_max_pd,3),     
        'Mm_pi1' : round(Mm_pi1,2), 
        'Mm_pi2' : round(Mm_pi2,2), 
        'Mm_r_t1' : round(Mm_r_t1,2), 
        'Mm_r_t2' : round(Mm_r_t2,2),
        'Mm_r_t3' : round(Mm_r_t3,2),
        'Mmax_r_t1' : round(Mmax_r_t1,2), 
        'x_max_r_t1' : round(x_max_r_t1,3), 
        'Mmax_r_t2' : round(Mmax_r_t2,2),   
        'x_max_r_t2' : round(x_max_r_t2,3),
        'Mmax_r_t3' : round(Mmax_r_t3,2),   
        'x_max_r_t3' : round(x_max_r_t3,3),
        'Mmax_r' : round(Mmax_r,2),   
        'x_max_r' : round(x_max_r,3), 
        'V12': round(V12,2),
        'V21': round(V21,2),
        'V23': round(V23,2),
        'V32': round(V32,2),
        'V34': round(V34,2),
        'V43': round(V43,2),
        'V87': round(V87,2),
        'V78': round(V78,2),
        'V76': round(V76,2),
        'V67': round(V67,2),
        'V65': round(V65,2),
        'V56': round(V56,2),
        'V81': round(V81,2),
        'V18': round(V18,2),
        'V72': round(V72,2),
        'V27': round(V27,2),
        'V63': round(V63,2),
        'V36': round(V36,2),
        'V54': round(V54,2),
        'V45': round(V45,2),
        'R12': round(R12,2),
        'R21': round(R21,2),
        'R23': round(R23,2),
        'R32': round(R32,2),
        'R34': round(R34,2),
        'R43': round(R43,2),
        'R87': round(R87,2),
        'R78': round(R78,2),
        'R76': round(R76,2),
        'R67': round(R67,2),
        'R65': round(R65,2),
        'R56': round(R56,2),
        'p1': round(p,2),
        'p2': round(2*p/3,2),
        'q2': round(q2,2),
        'q1': round(q1,2)
    }
  
def calcul_sollicitations_sous_charges_UDL_3comp_2travee_chargees_config2(et, er, ep, l, h, lr, phi, Hr):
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
    I1 = (et * 1000)**3 * 1000 / 12
    I2 = (ep * 1000)**3 * 1000 / 12
    I3 = (er * 1000)**3 * 1000 / 12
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
    
    moments_encastres_piedroit_gauche = calcul_moments_encastres_sous_q1_q2(q1 = q1, q2 = q2, l = h + et/2 + er/2)
    m81, m18 = moments_encastres_piedroit_gauche['M_1'], moments_encastres_piedroit_gauche['M_2']
    moments_encastres_piedroit_droit = calcul_moments_encastres_sous_q1_q2(q1 = -q1, q2 = -q2, l = h + et/2 + er/2)
    m54, m45 = moments_encastres_piedroit_droit['M_1'], moments_encastres_piedroit_droit['M_2']
    
    moments_encastres_travee1_tablier =  calcul_moments_encastres_sous_q(p,L)
    moments_encastres_travee3_tablier =  calcul_moments_encastres_sous_q(p,L)
    moments_encastres_travee1_radier =  calcul_moments_encastres_sous_q(-2*p/3,L)
    moments_encastres_travee2_radier =  calcul_moments_encastres_sous_q(-2*p/3,L)
    moments_encastres_travee3_radier =  calcul_moments_encastres_sous_q(-2*p/3,L)

    
    m12, m21 = moments_encastres_travee1_tablier['M_1'], moments_encastres_travee1_tablier['M_2']
    m34, m43 = moments_encastres_travee3_tablier['M_1'], moments_encastres_travee3_tablier['M_2']
    m87, m78 = moments_encastres_travee1_radier['M_1'], moments_encastres_travee1_radier['M_2']
    m76, m67 = moments_encastres_travee2_radier['M_1'], moments_encastres_travee2_radier['M_2']
    m65, m56 = moments_encastres_travee3_radier['M_1'], moments_encastres_travee3_radier['M_2']
    
    m23, m32, m27, m72, m36, m63 = 0, 0, 0, 0, 0, 0
    
    moments_encastres = {
        'm12':m12,
        'm18':m18,
        'm21':m21,
        'm23':m23,
        'm27':m27,
        'm32':m32,
        'm34':m34,
        'm34':m36,
        'm43':m43,
        'm45':m45,
        'm54':m54,
        'm56':m56,
        'm65':m65,
        'm67':m67,
        'm63':m63,
        'm76':m76,
        'm72':m72,
        'm78':m78,
        'm87':m87,
        'm81':m81,
    }

    moments_appuis = calcul_moments_appuis(moments_encastres, H = h + et/2 + er/2 , L = L, I1 = I1,I2 = I2,I3 = I3)
    M12 = moments_appuis['M12']
    M18 = moments_appuis['M18']
    M21 = moments_appuis['M21']
    M23 = moments_appuis['M23']
    M27 = moments_appuis['M27']
    M32 = moments_appuis['M32']
    M34 = moments_appuis['M34']
    M36 = moments_appuis['M36']
    M43 = moments_appuis['M43']
    M45 = moments_appuis['M45']
    M54 = moments_appuis['M54']
    M56 = moments_appuis['M56']
    M65 = moments_appuis['M65']
    M67 = moments_appuis['M67']
    M63 = moments_appuis['M63']
    M76 = moments_appuis['M76']
    M78 = moments_appuis['M78']
    M72 = moments_appuis['M72']
    M87 = moments_appuis['M87']
    M81 = moments_appuis['M81']   
    
    # Moments à mi portée de chaque travée du dalot
    Mm_t_t1 = calcul_moment_en_travee_sous_charge_q(q=p, x=(L)/2, l = L, M1=M12, M2=M21)
    V12 = calcul_effort_tranchant_sous_charge_q(x=0, l=L, q= p, M1=M12, M2=M21)
    V21 = calcul_effort_tranchant_sous_charge_q(x=L, l=L, q= p, M1=M12, M2=M21)
    reactions_12 = calcul_reaction_aux_appuis_sous_charges_q(l=L, q=p, M1=M12, M2=M21)
    R12, R21 = reactions_12['R1'], reactions_12['R2'] 
    moment_max_travee1_tablier = calcul_moment_max_en_travee_sous_charge_q(l = L, q=p, M1=M12, M2=M21)
    Mmax_t_t1, x_max_t_t1 = moment_max_travee1_tablier['Mmax'], moment_max_travee1_tablier['x_max']
            
    Mm_t_t2 = calcul_moment_en_travee_dues_aux_moments_aux_appuis(x=(L)/2, l = L, M1=M23, M2=M32)
    V23 = calcul_effort_tranchant_dues_aux_moments(l=L, M1=M23, M2=M32)
    V32 = calcul_effort_tranchant_dues_aux_moments(l=L, M1=M23, M2=M32)
    reactions_23 = calcul_reactions_dues_aux_moments_aux_appuis(l=L, M1=M23, M2=M32)
    R23, R32 = reactions_23['R1'], reactions_23['R2'] 
    moment_max_travee2_tablier = calcul_moment_max_en_travee_dues_aux_moments_aux_appuis(l = L, M1=M23, M2=M32)
    Mmax_t_t2, x_max_t_t2 = moment_max_travee2_tablier['Mmax'], moment_max_travee2_tablier['x_max']
    
    Mm_t_t3 = calcul_moment_en_travee_sous_charge_q(q = p, x=(L)/2, l = L, M1=M34, M2=M43)
    V34 = calcul_effort_tranchant_sous_charge_q(x=0, l=L, q=p, M1=M34, M2=M43)
    V43 = calcul_effort_tranchant_sous_charge_q(x=L, l=L, q=p, M1=M34, M2=M43)
    reactions_34 = calcul_reaction_aux_appuis_sous_charges_q(l=L, q=p, M1=M34, M2=M43)
    R34, R43 = reactions_34['R1'], reactions_34['R2'] 
    moment_max_travee3_tablier = calcul_moment_max_en_travee_sous_charge_q(l=L, q = p, M1=M34, M2=M43)
    Mmax_t_t3 = moment_max_travee3_tablier['Mmax']
    x_max_t_t3 = moment_max_travee3_tablier['x_max']
    
    
    Mmax_t = max(abs(Mmax_t_t1), abs(Mmax_t_t2), abs(Mmax_t_t3))
    if Mmax_t == abs(Mmax_t_t1):
        Mmax_t = Mmax_t_t1
        x_max_t = x_max_t_t1
    elif Mmax_t == abs(Mmax_t_t2):
        Mmax_t = Mmax_t_t2
        x_max_t = x_max_t_t2 + L
    else:
        Mmax_t = Mmax_t_t3
        x_max_t = x_max_t_t3 + 2*L
    
    Mm_pg = calcul_moment_en_travee_sous_charge_q1_q2(x=H/2, q1 = q1, q2 = q2, l = H, M1 = M81, M2=M18)
    moment_max_piedroit_gauche = calcul_moment_max_en_travee_sous_charge_q1_q2(q1 = q1, q2 = q2, l = H, M1 = M81, M2=M18)
    Mmax_pg, x_max_pg = moment_max_piedroit_gauche['Mmax'], moment_max_piedroit_gauche['x_max']
    Mm_pd = calcul_moment_en_travee_sous_charge_q1_q2(x=H/2, q1 = -q1, q2 = -q2, l = H, M1 = M54, M2=M45)
    moment_max_piedroit_droit = calcul_moment_max_en_travee_sous_charge_q1_q2(q1 = -q1, q2 = -q2, l = H, M1 = M54, M2=M45)
    Mmax_pd, x_max_pd = moment_max_piedroit_droit['Mmax'], moment_max_piedroit_droit['x_max']
    Mm_pi1 = (M72 + M27)/2
    Mm_pi2 = (M63 + M36)/2
    
    Mm_r_t1 = calcul_moment_en_travee_sous_charge_q(q = -2*p/3, x=(L)/2, l = L, M1=M87, M2=M78)
    V87 = calcul_effort_tranchant_sous_charge_q(x=0, l=L, q=-2*p/3, M1=M87, M2=M78)
    V78 = calcul_effort_tranchant_sous_charge_q(x=L, l=L, q=-2*p/3, M1=M87, M2=M78)
    reactions_87 = calcul_reaction_aux_appuis_sous_charges_q(l=L, q=-2*p/3,M1=M87, M2=M78 )
    R87, R78 = reactions_87['R1'], reactions_87['R2']
    moment_max_travee1_radier = calcul_moment_max_en_travee_sous_charge_q(q=-2*p/3 , l = L, M1=M87, M2=M78)
    Mmax_r_t1, x_max_r_t1 = moment_max_travee1_radier['Mmax'], moment_max_travee1_radier['x_max']
    
    
    Mm_r_t2 = calcul_moment_en_travee_sous_charge_q(q = -2*p/3, x=(L)/2, l = L, M1=M76, M2=M67)
    V76 = calcul_effort_tranchant_sous_charge_q(x=0, q=-2*p/3, l=L, M1=M76, M2=M67)
    V67 = calcul_effort_tranchant_sous_charge_q(x=L, q=-2*p/3, l=L, M1=M76, M2=M67)
    reactions_76 = calcul_reaction_aux_appuis_sous_charges_q(l=L,q=-2*p/3,M1=M76, M2=M67 )
    R76, R67 = reactions_76['R1'], reactions_76['R2']
    moment_max_travee2_radier = calcul_moment_max_en_travee_sous_charge_q(q=-2*p/3 , l = L, M1=M76, M2=M67)
    Mmax_r_t2, x_max_r_t2 = moment_max_travee2_radier['Mmax'], moment_max_travee2_radier['x_max']
    
    Mm_r_t3 = calcul_moment_en_travee_sous_charge_q(q = -2*p/3, x=(L)/2, l = L, M1=M65, M2=M56)
    V65 = calcul_effort_tranchant_sous_charge_q(x=0, q=-2*p/3, l=L, M1=M65, M2=M56)
    V56 = calcul_effort_tranchant_sous_charge_q(x=L, q=-2*p/3, l=L, M1=M65, M2=M56)
    reactions_65 = calcul_reaction_aux_appuis_sous_charges_q(l=L,q=-2*p/3,M1=M65, M2=M56 )
    R65, R56 = reactions_65['R1'], reactions_65['R2']
    moment_max_travee3_radier = calcul_moment_max_en_travee_sous_charge_q(q=-2*p/3 , l = L, M1=M65, M2=M56)
    Mmax_r_t3, x_max_r_t3 = moment_max_travee3_radier['Mmax'], moment_max_travee3_radier['x_max']

    V81 = calcul_effort_tranchant_sous_charge_q1_q2(x=0,q1=q1,q2=q2, l=H, M1=M81, M2=M18) 
    V18 = calcul_effort_tranchant_sous_charge_q1_q2(x=H,q1=q1,q2=q2, l=H, M1=M81, M2=M18)
    V72 = calcul_effort_tranchant_dues_aux_moments(l=H, M1=M72, M2=M27)
    V27 = calcul_effort_tranchant_dues_aux_moments(l=H, M1=M72, M2=M27)
    V63 = calcul_effort_tranchant_dues_aux_moments(l=H, M1=M63, M2=M36)
    V36 = calcul_effort_tranchant_dues_aux_moments(l=H, M1=M63, M2=M36)
    V54 = calcul_effort_tranchant_dues_aux_moments(l=H, M1=M54, M2=M45)
    V45 = calcul_effort_tranchant_dues_aux_moments(l=H, M1=M54, M2=M45)
    
    Mmax_r = max(abs(Mmax_r_t1), abs(Mmax_r_t2), abs(Mmax_r_t3))
    if Mmax_r == abs(Mmax_r_t1):
        Mmax_r = Mmax_r_t1
        x_max_r = x_max_r_t1
    elif Mmax_r == abs(Mmax_r_t2):
        Mmax_r = Mmax_r_t2
        x_max_r = x_max_r_t2 + L
    else:
        Mmax_r = Mmax_r_t3
        x_max_r = x_max_r_t3 + 2*L

    return {
        'M12' : round(M12,2),
        'M18' : round(M18,2),
        'M21' : round(M21,2),
        'M23' : round(M23,2),
        'M27' : round(M27,2),
        'M32' : round(M32,2),
        'M34' : round(M34,2),
        'M36' : round(M36,2),
        'M43' : round(M43,2),
        'M45' : round(M45,2),
        'M54' : round(M54,2),
        'M56' : round(M56,2),
        'M65' : round(M65,2),
        'M67' : round(M67,2),
        'M63' : round(M63,2),
        'M76' : round(M76,2),
        'M78' : round(M78,2),
        'M72' : round(M72,2),
        'M87' : round(M87,2),
        'M81' : round(M81,2),  
        'Mm_t_t1' : round(Mm_t_t1,2), 
        'Mm_t_t2' : round(Mm_t_t2,2),
        'Mm_t_t3' : round(Mm_t_t3,2),
        'Mmax_t_t1' : round(Mmax_t_t1,2), 
        'x_max_t_t1' : round(x_max_t_t1,3), 
        'Mmax_t_t2' : round(Mmax_t_t2,2),   
        'x_max_t_t2' : round(x_max_t_t2,3),  
        'Mmax_t' : round(Mmax_t,2),   
        'x_max_t' : round(x_max_t,3),  
        'Mm_pg' : round(Mm_pg,2), 
        'Mmax_pg': round(Mmax_pg,2),
        'x_max_pg': round(x_max_pg,3),
        'Mm_pd': round(Mm_pd,2),
        'Mmax_pd': round(Mmax_pd,2),
        'x_max_pd': round(x_max_pd,3),     
        'Mm_pi1' : round(Mm_pi1,2), 
        'Mm_pi2' : round(Mm_pi2,2), 
        'Mm_r_t1' : round(Mm_r_t1,2), 
        'Mm_r_t2' : round(Mm_r_t2,2),
        'Mm_r_t3' : round(Mm_r_t3,2),
        'Mmax_r_t1' : round(Mmax_r_t1,2), 
        'x_max_r_t1' : round(x_max_r_t1,3), 
        'Mmax_r_t2' : round(Mmax_r_t2,2),   
        'x_max_r_t2' : round(x_max_r_t2,3),
        'Mmax_r_t3' : round(Mmax_r_t3,2),   
        'x_max_r_t3' : round(x_max_r_t3,3),
        'Mmax_r' : round(Mmax_r,2),   
        'x_max_r' : round(x_max_r,3), 
        'V12': round(V12,2),
        'V21': round(V21,2),
        'V23': round(V23,2),
        'V32': round(V32,2),
        'V34': round(V34,2),
        'V43': round(V43,2),
        'V87': round(V87,2),
        'V78': round(V78,2),
        'V76': round(V76,2),
        'V67': round(V67,2),
        'V65': round(V65,2),
        'V56': round(V56,2),
        'V81': round(V81,2),
        'V18': round(V18,2),
        'V72': round(V72,2),
        'V27': round(V27,2),
        'V63': round(V63,2),
        'V36': round(V36,2),
        'V54': round(V54,2),
        'V45': round(V45,2),
        'R12': round(R12,2),
        'R21': round(R21,2),
        'R23': round(R23,2),
        'R32': round(R32,2),
        'R34': round(R34,2),
        'R43': round(R43,2),
        'R87': round(R87,2),
        'R78': round(R78,2),
        'R76': round(R76,2),
        'R67': round(R67,2),
        'R65': round(R65,2),
        'R56': round(R56,2),
        'p1': round(p,2),
        'p2': round(2*p/3,2),
        'q2': round(q2,2),
        'q1': round(q1,2)
    }
  
def calcul_sollicitations_sous_charges_UDL_3comp_3travee_chargees(et, er, ep, l, h, lr, phi, Hr):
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
    I1 = (et * 1000)**3 * 1000 / 12
    I2 = (ep * 1000)**3 * 1000 / 12
    I3 = (er * 1000)**3 * 1000 / 12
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
    
    moments_encastres_piedroit_gauche = calcul_moments_encastres_sous_q1_q2(q1 = q1, q2 = q2, l = h + et/2 + er/2)
    m81, m18 = moments_encastres_piedroit_gauche['M_1'], moments_encastres_piedroit_gauche['M_2']
    moments_encastres_piedroit_droit = calcul_moments_encastres_sous_q1_q2(q1 = -q1, q2 = -q2, l = h + et/2 + er/2)
    m54, m45 = moments_encastres_piedroit_droit['M_1'], moments_encastres_piedroit_droit['M_2']
    
    moments_encastres_travee1_tablier =  calcul_moments_encastres_sous_q(p,L)
    moments_encastres_travee2_tablier =  calcul_moments_encastres_sous_q(p,L)
    moments_encastres_travee3_tablier =  calcul_moments_encastres_sous_q(p,L)
    moments_encastres_travee1_radier =  calcul_moments_encastres_sous_q(-p,L)
    moments_encastres_travee2_radier =  calcul_moments_encastres_sous_q(-p,L)
    moments_encastres_travee3_radier =  calcul_moments_encastres_sous_q(-p,L)

    
    m12, m21 = moments_encastres_travee1_tablier['M_1'], moments_encastres_travee1_tablier['M_2']
    m23, m32 = moments_encastres_travee2_tablier['M_1'], moments_encastres_travee2_tablier['M_2']
    m34, m43 = moments_encastres_travee3_tablier['M_1'], moments_encastres_travee3_tablier['M_2']
    m87, m78 = moments_encastres_travee1_radier['M_1'], moments_encastres_travee1_radier['M_2']
    m76, m67 = moments_encastres_travee2_radier['M_1'], moments_encastres_travee2_radier['M_2']
    m65, m56 = moments_encastres_travee3_radier['M_1'], moments_encastres_travee3_radier['M_2']
    
    m27, m72, m36, m63 = 0, 0, 0, 0
    
    moments_encastres = {
        'm12':m12,
        'm18':m18,
        'm21':m21,
        'm23':m23,
        'm27':m27,
        'm32':m32,
        'm34':m34,
        'm34':m36,
        'm43':m43,
        'm45':m45,
        'm54':m54,
        'm56':m56,
        'm65':m65,
        'm67':m67,
        'm63':m63,
        'm76':m76,
        'm72':m72,
        'm78':m78,
        'm87':m87,
        'm81':m81,
    }

    moments_appuis = calcul_moments_appuis(moments_encastres, H = h + et/2 + er/2 , L = L, I1 = I1,I2 = I2,I3 = I3)
    M12 = moments_appuis['M12']
    M18 = moments_appuis['M18']
    M21 = moments_appuis['M21']
    M23 = moments_appuis['M23']
    M27 = moments_appuis['M27']
    M32 = moments_appuis['M32']
    M34 = moments_appuis['M34']
    M36 = moments_appuis['M36']
    M43 = moments_appuis['M43']
    M45 = moments_appuis['M45']
    M54 = moments_appuis['M54']
    M56 = moments_appuis['M56']
    M65 = moments_appuis['M65']
    M67 = moments_appuis['M67']
    M63 = moments_appuis['M63']
    M76 = moments_appuis['M76']
    M78 = moments_appuis['M78']
    M72 = moments_appuis['M72']
    M87 = moments_appuis['M87']
    M81 = moments_appuis['M81']   
    
    # Moments à mi portée de chaque travée du dalot
    Mm_t_t1 = calcul_moment_en_travee_sous_charge_q(q=p, x=(L)/2, l = L, M1=M12, M2=M21)
    V12 = calcul_effort_tranchant_sous_charge_q(x=0, l=L, q= p, M1=M12, M2=M21)
    V21 = calcul_effort_tranchant_sous_charge_q(x=L, l=L, q= p, M1=M12, M2=M21)
    reactions_12 = calcul_reaction_aux_appuis_sous_charges_q(l=L, q=p, M1=M12, M2=M21)
    R12, R21 = reactions_12['R1'], reactions_12['R2'] 
    moment_max_travee1_tablier = calcul_moment_max_en_travee_sous_charge_q(l = L, q=p, M1=M12, M2=M21)
    Mmax_t_t1, x_max_t_t1 = moment_max_travee1_tablier['Mmax'], moment_max_travee1_tablier['x_max']
            
    Mm_t_t2 = calcul_moment_en_travee_sous_charge_q(q=p, x=(L)/2, l = L, M1=M23, M2=M32)
    V23 = calcul_effort_tranchant_sous_charge_q(x=0, l=L, q= p, M1=M23, M2=M32)
    V32 = calcul_effort_tranchant_sous_charge_q(x=L, l=L, q= p, M1=M23, M2=M32)
    reactions_23 = calcul_reaction_aux_appuis_sous_charges_q(l=L, q=p, M1=M23, M2=M32)
    R23, R32 = reactions_23['R1'], reactions_23['R2'] 
    moment_max_travee2_tablier = calcul_moment_max_en_travee_sous_charge_q(l = L, q=p, M1=M23, M2=M32)
    Mmax_t_t2, x_max_t_t2 = moment_max_travee2_tablier['Mmax'], moment_max_travee2_tablier['x_max']
    
    Mm_t_t3 = calcul_moment_en_travee_sous_charge_q(q = p, x=(L)/2, l = L, M1=M34, M2=M43)
    V34 = calcul_effort_tranchant_sous_charge_q(x=0, l=L, q=p, M1=M34, M2=M43)
    V43 = calcul_effort_tranchant_sous_charge_q(x=L, l=L, q=p, M1=M34, M2=M43)
    reactions_34 = calcul_reaction_aux_appuis_sous_charges_q(l=L, q=p, M1=M34, M2=M43)
    R34, R43 = reactions_34['R1'], reactions_34['R2'] 
    moment_max_travee3_tablier = calcul_moment_max_en_travee_sous_charge_q(l=L, q = p, M1=M34, M2=M43)
    Mmax_t_t3 = moment_max_travee3_tablier['Mmax']
    x_max_t_t3 = moment_max_travee3_tablier['x_max']
    
    
    Mmax_t = max(abs(Mmax_t_t1), abs(Mmax_t_t2), abs(Mmax_t_t3))
    if Mmax_t == abs(Mmax_t_t1):
        Mmax_t = Mmax_t_t1
        x_max_t = x_max_t_t1
    elif Mmax_t == abs(Mmax_t_t2):
        Mmax_t = Mmax_t_t2
        x_max_t = x_max_t_t2 + L
    else:
        Mmax_t = Mmax_t_t3
        x_max_t = x_max_t_t3 + 2*L
    
    Mm_pg = calcul_moment_en_travee_sous_charge_q1_q2(x=H/2, q1 = q1, q2 = q2, l = H, M1 = M81, M2=M18)
    moment_max_piedroit_gauche = calcul_moment_max_en_travee_sous_charge_q1_q2(q1 = q1, q2 = q2, l = H, M1 = M81, M2=M18)
    Mmax_pg, x_max_pg = moment_max_piedroit_gauche['Mmax'], moment_max_piedroit_gauche['x_max']
    Mm_pd = calcul_moment_en_travee_sous_charge_q1_q2(x=H/2, q1 = -q1, q2 = -q2, l = H, M1 = M54, M2=M45)
    moment_max_piedroit_droit = calcul_moment_max_en_travee_sous_charge_q1_q2(q1 = -q1, q2 = -q2, l = H, M1 = M54, M2=M45)
    Mmax_pd, x_max_pd = moment_max_piedroit_droit['Mmax'], moment_max_piedroit_droit['x_max']
    Mm_pi1 = (M72 + M27)/2
    Mm_pi2 = (M63 + M36)/2
    
    Mm_r_t1 = calcul_moment_en_travee_sous_charge_q(q = -p, x=(L)/2, l = L, M1=M87, M2=M78)
    V87 = calcul_effort_tranchant_sous_charge_q(x=0, l=L, q=-p, M1=M87, M2=M78)
    V78 = calcul_effort_tranchant_sous_charge_q(x=L, l=L, q=-p, M1=M87, M2=M78)
    reactions_87 = calcul_reaction_aux_appuis_sous_charges_q(l=L, q=-p,M1=M87, M2=M78 )
    R87, R78 = reactions_87['R1'], reactions_87['R2']
    moment_max_travee1_radier = calcul_moment_max_en_travee_sous_charge_q(q=-p , l = L, M1=M87, M2=M78)
    Mmax_r_t1, x_max_r_t1 = moment_max_travee1_radier['Mmax'], moment_max_travee1_radier['x_max']
    
    
    Mm_r_t2 = calcul_moment_en_travee_sous_charge_q(q = -p, x=(L)/2, l = L, M1=M76, M2=M67)
    V76 = calcul_effort_tranchant_sous_charge_q(x=0, q=-p, l=L, M1=M76, M2=M67)
    V67 = calcul_effort_tranchant_sous_charge_q(x=L, q=-p, l=L, M1=M76, M2=M67)
    reactions_76 = calcul_reaction_aux_appuis_sous_charges_q(l=L,q=-p,M1=M76, M2=M67 )
    R76, R67 = reactions_76['R1'], reactions_76['R2']
    moment_max_travee2_radier = calcul_moment_max_en_travee_sous_charge_q(q=-p , l = L, M1=M76, M2=M67)
    Mmax_r_t2, x_max_r_t2 = moment_max_travee2_radier['Mmax'], moment_max_travee2_radier['x_max']
    
    Mm_r_t3 = calcul_moment_en_travee_sous_charge_q(q = -p, x=(L)/2, l = L, M1=M65, M2=M56)
    V65 = calcul_effort_tranchant_sous_charge_q(x=0, q=-p, l=L, M1=M65, M2=M56)
    V56 = calcul_effort_tranchant_sous_charge_q(x=L, q=-p, l=L, M1=M65, M2=M56)
    reactions_65 = calcul_reaction_aux_appuis_sous_charges_q(l=L,q=-p,M1=M65, M2=M56 )
    R65, R56 = reactions_65['R1'], reactions_65['R2']
    moment_max_travee3_radier = calcul_moment_max_en_travee_sous_charge_q(q=-p , l = L, M1=M65, M2=M56)
    Mmax_r_t3, x_max_r_t3 = moment_max_travee3_radier['Mmax'], moment_max_travee3_radier['x_max']

    V81 = calcul_effort_tranchant_sous_charge_q1_q2(x=0,q1=q1,q2=q2, l=H, M1=M81, M2=M18) 
    V18 = calcul_effort_tranchant_sous_charge_q1_q2(x=H,q1=q1,q2=q2, l=H, M1=M81, M2=M18)
    V72 = calcul_effort_tranchant_dues_aux_moments(l=H, M1=M72, M2=M27)
    V27 = calcul_effort_tranchant_dues_aux_moments(l=H, M1=M72, M2=M27)
    V63 = calcul_effort_tranchant_dues_aux_moments(l=H, M1=M63, M2=M36)
    V36 = calcul_effort_tranchant_dues_aux_moments(l=H, M1=M63, M2=M36)
    V54 = calcul_effort_tranchant_dues_aux_moments(l=H, M1=M54, M2=M45)
    V45 = calcul_effort_tranchant_dues_aux_moments(l=H, M1=M54, M2=M45)
    
    Mmax_r = max(abs(Mmax_r_t1), abs(Mmax_r_t2), abs(Mmax_r_t3))
    if Mmax_r == abs(Mmax_r_t1):
        Mmax_r = Mmax_r_t1
        x_max_r = x_max_r_t1
    elif Mmax_r == abs(Mmax_r_t2):
        Mmax_r = Mmax_r_t2
        x_max_r = x_max_r_t2 + L
    else:
        Mmax_r = Mmax_r_t3
        x_max_r = x_max_r_t3 + 2*L

    return {
        'M12' : round(M12,2),
        'M18' : round(M18,2),
        'M21' : round(M21,2),
        'M23' : round(M23,2),
        'M27' : round(M27,2),
        'M32' : round(M32,2),
        'M34' : round(M34,2),
        'M36' : round(M36,2),
        'M43' : round(M43,2),
        'M45' : round(M45,2),
        'M54' : round(M54,2),
        'M56' : round(M56,2),
        'M65' : round(M65,2),
        'M67' : round(M67,2),
        'M63' : round(M63,2),
        'M76' : round(M76,2),
        'M78' : round(M78,2),
        'M72' : round(M72,2),
        'M87' : round(M87,2),
        'M81' : round(M81,2),  
        'Mm_t_t1' : round(Mm_t_t1,2), 
        'Mm_t_t2' : round(Mm_t_t2,2),
        'Mm_t_t3' : round(Mm_t_t3,2),
        'Mmax_t_t1' : round(Mmax_t_t1,2), 
        'x_max_t_t1' : round(x_max_t_t1,3), 
        'Mmax_t_t2' : round(Mmax_t_t2,2),   
        'x_max_t_t2' : round(x_max_t_t2,3),  
        'Mmax_t' : round(Mmax_t,2),   
        'x_max_t' : round(x_max_t,3),  
        'Mm_pg' : round(Mm_pg,2), 
        'Mmax_pg': round(Mmax_pg,2),
        'x_max_pg': round(x_max_pg,3),
        'Mm_pd': round(Mm_pd,2),
        'Mmax_pd': round(Mmax_pd,2),
        'x_max_pd': round(x_max_pd,3),     
        'Mm_pi1' : round(Mm_pi1,2), 
        'Mm_pi2' : round(Mm_pi2,2), 
        'Mm_r_t1' : round(Mm_r_t1,2), 
        'Mm_r_t2' : round(Mm_r_t2,2),
        'Mm_r_t3' : round(Mm_r_t3,2),
        'Mmax_r_t1' : round(Mmax_r_t1,2), 
        'x_max_r_t1' : round(x_max_r_t1,3), 
        'Mmax_r_t2' : round(Mmax_r_t2,2),   
        'x_max_r_t2' : round(x_max_r_t2,3),
        'Mmax_r_t3' : round(Mmax_r_t3,2),   
        'x_max_r_t3' : round(x_max_r_t3,3),
        'Mmax_r' : round(Mmax_r,2),   
        'x_max_r' : round(x_max_r,3), 
        'V12': round(V12,2),
        'V21': round(V21,2),
        'V23': round(V23,2),
        'V32': round(V32,2),
        'V34': round(V34,2),
        'V43': round(V43,2),
        'V87': round(V87,2),
        'V78': round(V78,2),
        'V76': round(V76,2),
        'V67': round(V67,2),
        'V65': round(V65,2),
        'V56': round(V56,2),
        'V81': round(V81,2),
        'V18': round(V18,2),
        'V72': round(V72,2),
        'V27': round(V27,2),
        'V63': round(V63,2),
        'V36': round(V36,2),
        'V54': round(V54,2),
        'V45': round(V45,2),
        'R12': round(R12,2),
        'R21': round(R21,2),
        'R23': round(R23,2),
        'R32': round(R32,2),
        'R34': round(R34,2),
        'R43': round(R43,2),
        'R87': round(R87,2),
        'R78': round(R78,2),
        'R76': round(R76,2),
        'R67': round(R67,2),
        'R65': round(R65,2),
        'R56': round(R56,2),
        'p1': round(p,2),
        'p2': round(p,2),
        'q2': round(q2,2),
        'q1': round(q1,2)
    }
  
