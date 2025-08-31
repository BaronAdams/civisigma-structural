from pathlib import Path
from typing import Literal
import math
import sys
current_dir = Path(__file__).parent
sys.path.append(str(current_dir.parent))
from artworks.modules.normes.eurocodes.EC2.materiaux import *
from artworks.modules.normes.eurocodes.EC2.flexion import *
sys.path.append(str(current_dir.parent.parent.parent.parent))
from artworks.utils.types import *
from artworks.modules.physique.grandeurs import *

def calcul_µlu_flexion_composee(fck, fyk, ductilite, alpha_e, alpha_cc, gamma_M, gamma_N, vu,palier:Literal["I","H"]):
    εcu2 = 3.5/1000
    εc = εcu2
    gamma_c = 1.5
    gamma_s = 1.15
    if fck <= 50 :
        lamda = 0.8
        neta = 1
    else:
        lamda = 0.8 - (fck - 50)/400
        neta = 1 - (fck - 50)/200
    k1 = 0.6
    vs = vu/gamma_N * (neta * alpha_cc)/(k1 * gamma_c)
    µ_cu_lim = (1 - (1-vu)**2)/2
    µ1 = µ_cu_lim
    µ2 = 0.48
    µ_lu = None
    
    while 1 :
        µ_cu = (µ1 + µ2)/2
        
        εs1, A, B = 0, 0, 0
        if palier == "H":
            εs1, A, B = 0, fyk/gamma_s, 0
        else:
            lamda_dot_alpha_u = 1 - (1 - 2*µ_cu)**0.5
            εs1 = εc * (lamda - lamda_dot_alpha_u)/(lamda_dot_alpha_u)
            if ductilite == "A":
                A = 432.71
                B = 952.38
            elif ductilite == "B":
                A = 433.20
                B = 727.27
            elif ductilite == "C":
                A = 432.84
                B = 895.52
        sigma_s1 = A + B*εs1
        rho_s = (1 - (1 - 2*µ_cu)**0.5 - vu) * neta * alpha_cc * fck / (gamma_c * sigma_s1)
        alpha1 = vs - alpha_e * rho_s + ((vs - alpha_e * rho_s)**2 + 2*alpha_e*rho_s)**0.5
        µs = 0.5 * alpha1 * (1 - alpha1/3)
        µ = µs * gamma_M * k1 * gamma_c / (neta * alpha_cc)
        delta_µ = µ2 - µ1
        if delta_μ <= 10**(-5) :
            µ_lu = (µ1 + µ2)/2
            break
        else:
            if µ <= µ_cu : µ2 = µ
            else: µ1 = µ
            continue
    
    return µ_lu
     
def calcul_aciers_elu_section_rectangulaire_en_flexion_composee(b:Length, h:Length, lo:Length, cnom:Length, diametre_barre:Length, classe_beton:Concrete_Class, classe_acier: Steel_Class, classe_ciment:Cement_Class,classe_exposition:str, ho:Length, t:int,NEd:Force, Nser:Force, MEd:Moment, Mser:Moment, type_ouvrage: Literal["P","B"], palier: Literal["I","H"]="H"):
    RH = calcul_humidite_relative(classe_exposition)
    Es = 2e5
    Ec_eff = calcul_module_effectif_tangent(classe_beton, classe_ciment, RH, ho.to_m(), t)

    alpha_e = Es / Ec_eff
    As1_u, As2 = 0,0
    As_min, As_min1, As_min2 = None, None, None
    
    fck = calcul_resistance_caracteristique_compression(classe_beton, classe_ciment, t)
    if fck <= 50 :
        lamda = 0.8
        neta = 1
    else:
        lamda = 0.8 - (fck - 50)/400
        neta = 1 - (fck - 50)/200
    
    if type_ouvrage == "B":
        alpha_cc = 1
    elif type_ouvrage == "P":
        alpha_cc = 0.8 
    gamma_c = 1.5
    gamma_s = 1.15
    fcu = neta * alpha_cc * fck / gamma_c 
    fcd = alpha_cc * fck / gamma_c 
    fctm = calcul_resistance_traction_28j(classe_beton)
    fyk, ductilite = extract_steel_info(classe_acier)  
    fyd = fyk / gamma_s
    d = Length(h.to_m() - cnom.to_m() - diametre_barre.to_m()/2)
    d_prime = Length(cnom.to_m() + diametre_barre.to_m()/2)
    gamma_N = NEd.to_MN()/Nser.to_MN()
    
    if NEd.to_kN() > 0 :
        e1 = MEd.to_kNm()/NEd.to_kN()
        A, B, C = 0.7, 1.1, 0.7
        n = NEd.to_MN()/(b.to_m() * h.to_m()* fcd )
        i_min_h = h.to_m()/math.sqrt(12)
        lamda_f_h = lo.to_m()/i_min_h
        lamda_lim = 20*A*B*C/math.sqrt(n)
        if lamda_f_h <= lamda_lim :
            print("Calcul en flexion composée")
        i_min_b = b.to_m()/math.sqrt(12)
        lamda_f_b = lo.to_m()/i_min_b
        if lamda_f_b <= lamda_lim :
            print("Poteau calculé en compression simple")
        ei = lo.to_m()/400
        delta_e0 = 0
        e0_u = e1 + ei + delta_e0
        eA_u = e0_u + (d.to_m() - h.to_m()/2)
        MEdA = Moment(NEd.to_kN()*eA_u)
        
        e0_ser= Mser.to_kNm()/Nser.to_kN()
        eA_ser = e0_ser + (d.to_m() - h.to_m()/2)
        MserA = Moment(Nser.to_kN()*eA_ser)
        µ_BC = lamda * h.to_m()/d.to_m() * (1 - lamda * h.to_m()/(2 * d.to_m()) )
        µ_cu = MEdA.to_MNm()/ (b.to_m() * d.to_m()**2 * fcu )
        
        gamma_M = MEdA.to_MNm() / MserA.to_MNm()
        vu = NEd.to_MN() / (b.to_m() * d.to_m() * fcu)
        µ_lu = calcul_µlu_flexion_composee(fck, fyk, ductilite, alpha_e, alpha_cc, gamma_M, gamma_N, vu, palier)
        
        aciers_flexion_simple = calcul_aciers_elu_section_rectangulaire(classe_exposition,b,h,cnom,diametre_barre,classe_beton,classe_acier,classe_ciment,ho,t,MEd=MEdA, Mser=MserA, type_ouvrage=type_ouvrage, palier=palier,µ_lu= µ_lu)
        if µ_cu < µ_BC :
            print("Section partiellement tendue")
            As1_u = aciers_flexion_simple['As1_u'] - NEd.to_MN() * 1e4/aciers_flexion_simple['sigma_s1e']
            As2 = aciers_flexion_simple['As2']

        elif MEdA.to_MNm() - 10**(-4) * aciers_flexion_simple['As2'] * fyd * (d.to_m() - d_prime.to_m()) > µ_BC * b.to_m() * d.to_m()**2 * fcu :
            print("Section entièrement comprimée")
            if aciers_flexion_simple['As2'] == 0 :
                Phi = (0.3571 + NEd.to_MN() * (d.to_m() - d_prime.to_m())/(b * h**2 * fyd))/(0.8571 - d_prime.to_m()/h.to_m())
                εs_prime = 2/1000 + (3.437 - 8.019 * d_prime.to_m()/h.to_m()) * (1 - Phi)**0.5
                εc = calcul_ε_cu(fck)
                εs = εc * (1 - aciers_flexion_simple['alpha_u'])/aciers_flexion_simple['alpha_u']
                if εs_prime < εs :
                    sigma_s1 = Es * εs
                else:
                    sigma_s1 = fyd
                As1_u = NEd.to_MN() * Phi * b.to_m() * h.to_m() * fyd / sigma_s1
                As2 = 0
            else:
                As1_u = (MEdA.to_MNm() - (d.to_m() - 0.5*h.to_m()) * b.to_m() * h.to_m() * fyd) * 1e4 /(fcd*(d.to_m() - d_prime.to_m()))
                As2 = (NEd.to_MN() - b.to_m() * h.to_m() * fyd) * 1e4/fcd - As1_u
        As_min = aciers_flexion_simple['As_min']
    else:
        e0_u= MEd.to_kNm()/NEd.to_kN()
        eA_u = e0_u + (d.to_m() - h.to_m()/2)
        MEdA = Moment(NEd.to_kN()*eA_u)
        
        e0_ser= Mser.to_kNm()/Nser.to_kN()
        eA_ser = e0_ser + (d.to_m() - h.to_m()/2)
        MserA = Moment(Nser.to_kN()*eA_ser)
        
        if abs(e0_u) > h.to_m()/2 - d.to_m() :
            print("Section partiellement tendue")
            gamma_M = MEdA.to_MNm() / MserA.to_MNm()
            vu = NEd.to_MN() / (b.to_m() * d.to_m() * fcu)
            µ_lu = calcul_µlu_flexion_composee(fck, fyk, ductilite, alpha_e, alpha_cc, gamma_M, gamma_N, vu, palier)
            
            aciers_flexion_simple = calcul_aciers_elu_section_rectangulaire(classe_exposition,b,h,cnom,diametre_barre,classe_beton,classe_acier,classe_ciment,ho,t,MEd=MEdA, Mser=MserA, type_ouvrage=type_ouvrage, palier=palier,µ_lu= µ_lu)
            As1_u = aciers_flexion_simple['As1_u'] - NEd.to_MN() * 1e4/fyd
            As2 = aciers_flexion_simple['As2']
            As_min = aciers_flexion_simple['As_min']
        else:
            eA1 = h.to_m()/2 - d.to_m() - abs(e0_u)
            eA2 = h.to_m()/2 - d.to_m() + abs(e0_u)
            
            As1_u = NEd.to_MN() * eA2 * 1e4 /((eA1 + eA2)*fyd)
            As2 = NEd.to_MN() * eA1 * 1e4 /((eA1 + eA2)*fyd)
            
            rho = 1/3
            v_prime = h.to_m()/2
            v = v_prime
            Nf = Force(rho * v_prime * (b.to_m() * fctm)/(e0_ser - rho * v_prime),'MN')
            As_min1 = Nf.to_MN() * eA2 / (fyk * (eA1 + eA2))
            As_min2 = Nf.to_MN() * eA1 / (fyk * (eA1 + eA2))
    As_max = round(0.04 * b.to_cm() * d.to_cm(),2)
    return {
        'As1_u':round(As1_u),
        'As2':round(As2),
        'As_max':As_max,
        'As_min':round(As_min,2) if As_min else None,
        'As_min1':round(As_min1,2) if As_min1 else None,
        'As_min2':round(As_min2,2) if As_min2 else None
    }
