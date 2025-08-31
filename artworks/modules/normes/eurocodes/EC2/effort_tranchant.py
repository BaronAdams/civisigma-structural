from pathlib import Path
from typing import Literal
from artworks.modules.normes.eurocodes.EC2.materiaux import *

current_dir = Path(__file__).parent
sys.path.append(str(current_dir.parent.parent.parent.parent))
from artworks.utils.types import *
from artworks.modules.physique.grandeurs import *

def calcul_vmin(fck:float, k:float, nature_element:Literal["DR","P","D","V"]):
    expr_str = """"""
    gamma_c = 1.5
    value = 0
    if nature_element == "DR":
        value = round(math.sqrt(fck) * 0.34/gamma_c,2)
        expr_str= f"""<span> $0.34\\frac{{f_{{ck}}}}{{\\gamma_c}} = {value} $ </span> """
    elif nature_element == "D":
        value = round(0.035 * k**(3/4) * math.sqrt(fck)/gamma_c,2)
        expr_str= f"""<span> $0.035 k^{{3/4}} \\frac{{f_{{ck}}}}{{\\gamma_c}} = {value} $ </span> """
    elif nature_element == "P":
        value = round(0.035 * k**(3/2) * math.sqrt(fck)/gamma_c,2)
        expr_str= f"""<span> $0.035 k^{{3/2}} \\frac{{f_{{ck}}}}{{\\gamma_c}} = {value} $ </span> """
    elif nature_element == "V":
        value = round(math.sqrt(fck) * 0.35/gamma_c ,2)
        expr_str= f"""<span> $0.35\\frac{{f_{{ck}}}}{{\\gamma_c}} = {value} $ </span> """
    return { 'value':value, 'expr_str':expr_str }
    
    
def calcul_aciers_effort_tranchant(b:Length, h:Length, cnom:Length, diametre_barre:Length, As1: Area, As2: Area, n:int, VEd_pu: Force , pu: ForceLineique, VEd_Pu: Force, Pu: ForceLineique, av:Length, NEd: Force, classe_beton: Concrete_Class, classe_acier: Steel_Class, classe_ciment: Cement_Class, t:int, nature_element:Literal["DR","P","D","V"], methode:Literal["Inclinaison des bielles","Standard"]):
    fck = calcul_resistance_caracteristique_compression(classe_beton, classe_ciment, t)
    fctm = calcul_resistance_traction_28j(classe_beton)
    fctk_005= calcul_resistance_caracteristique_traction_ordre_005(classe_beton)
    fctd = calcul_resistance_traction(classe_beton)
    fcd = calcul_contrainte_compression_partie_rectiligne_diagramme_parabole_rectangle(classe_beton, classe_ciment, t)
    fyk, ductilite = extract_steel_info(classe_acier)  
    gamma_s = 1.15
    fyd = fyk / gamma_s
    alpha = 90
    alpha_rad = math.radians(alpha)
    cotg_alpha = 0
    if alpha != 90 :
        cotg_alpha = 1/(math.tan(alpha_rad))
    
    d = Length(h.to_cm() - cnom.to_cm() - diametre_barre.to_cm()/2,'cm')
    VEd = Force(VEd_Pu.to_MN() + VEd_pu.to_MN(),"MN")
    VEd0 = VEd
    VEd0_prime = VEd
    print("d =",d.to_m())
    if VEd_pu.to_MN() > VEd_Pu.to_MN():
        VEd0 = Force(VEd.to_MN() - pu.to_MN_per_m() * d.to_m(), 'MN')
        VEd0_prime = VEd0
        
    if VEd_Pu.value() :
        if 0.5 * d.to_m() <= av.to_m() < 2 * d.to_m() :
            beta = max(av.to_m()/(2 * d.to_m()),0.25)
            # print("beta ",beta)
            # print(VEd_pu.to_MN()," + ",beta," * ",VEd_Pu.to_MN())
            VEd0_prime = Force(VEd_pu.to_MN() + beta * VEd_Pu.to_MN(),'MN')
    
    rho_l = As1.to_cm2() / (b.to_cm() * d.to_cm())
    Ac = Area(round(b.to_mm() * h.to_mm(),2),'mm2')
    sigma_cp = NEd.to_N()/Ac.to_mm2()
    gamma_c = 1.5
    C_Rdc = 0.18 / gamma_c
    k = min(1 + math.sqrt(200/d.to_mm()), 2)
    k1 = 0.15
    vmin = calcul_vmin(fck, k, nature_element)['value']
    print("vmin = ",vmin)
    V_Rdc1 = Force((C_Rdc * k * (100* rho_l *fck)**(1/3) + k1 * sigma_cp )*b.to_m()*d.to_m(),'MN')
    V_Rdc2 = Force((vmin + k1 * sigma_cp)*b.to_m()*d.to_m(),'MN')
    print("V_Rdc1 = ",V_Rdc1.to_MN()," MN")
    print("V_Rdc2 = ",V_Rdc2.to_MN()," MN")
    V_Rdc = Force(max(V_Rdc1.to_MN(), V_Rdc2.to_MN()),'MN')
    
    if VEd_Pu.value() :
        nu = 0.6 * (1 - fck/250)
        if VEd.to_MN() > 0.5 * b.to_m() * d.to_m() * nu * fcd :
            raise Exception("Veuillez augmenter la section")
    
    print("V'Edo = ",VEd0_prime.to_MN()," MN")
    print("V_Rdc = ",V_Rdc.to_MN()," MN")
    if VEd0_prime.to_MN() < V_Rdc.to_MN() :
        if VEd0.to_MN() < V_Rdc.to_MN():
            z = Length(0.9 * d.to_m())
            nu_1 = 0.6 * (1 - fck/250)
            nu_0 = VEd.to_MN()/(b.to_m() * z.to_m() * nu_1 * fcd)
            cotg_theta = (1 + math.sqrt(1 - 4 * nu_0 **2))/(2*nu_0)
            V_Rdmax = Force(nu_1 * fcd * b.to_m() * z.to_m() * cotg_theta / ( 1 + cotg_theta**2 ),'MN')
            if VEd.to_MN() > V_Rdmax.to_MN():
                raise Exception("Veuillez augmenter la section")
            else:
                Asw_min_per_s = Area(0.08 * b.to_cm() * math.sin(alpha_rad) * math.sqrt(fck)/fyk,'cm2')
                return { 'Asw_min_per_s': round(Asw_min_per_s.value(),2) }
    else:
        z = Length(0.9 * d.to_m())
        nu_1 = 0.6 * (1 - fck/250)
        nu_0 = VEd.to_MN()/(b.to_m() * z.to_m() * nu_1 * fcd) 
        if methode == "Inclinaison des bielles":
            cotg_theta = (1 + math.sqrt(1 - 4 * nu_0 *(nu_0 - cotg_alpha)))/(2*nu_0)
            
            if cotg_theta >= 2.5 :
                cotg_theta = 2.5
                theta = 21.8
            else:
                if cotg_theta <= 1 :
                    cotg_theta = 1
                    theta = 45
        elif methode == "Standard":
            cotg_theta = 1
            theta = 45
        
        z = Length(0.9 * d.to_m())
        
        V_Rdmax = Force(nu_1 * fcd * b.to_m() * z.to_m() * (cotg_theta + cotg_alpha) / ( 1 + cotg_theta**2 ),'MN')
                              
        if VEd.to_MN() > V_Rdmax.to_MN():
                raise Exception("Veuillez augmenter la section")
        else:
            Asw_per_s = Area( VEd0_prime.to_MN() * 10**2 / (0.9 * d.to_m() * fyd *  math.sin(alpha_rad) * (cotg_theta + cotg_alpha)),'cm2')
            theta_0 = 1/Asw_per_s.to_cm2()
            Asw_max_per_s = Area( 0.5 * nu_1 * fcd * math.sin(alpha_rad) * b.to_cm() / (fyd * (1 - math.cos(alpha))),'cm2')
            theta_M = 1/Asw_max_per_s.to_cm2()
            if theta_M > theta_0 :
                raise Exception("Augmenter le coffrage")
            else:
                Asw_min_per_s = Area(0.08 * b.to_cm() * math.sin(alpha_rad) * math.sqrt(fck)/fyk,'cm2')
                theta_m = 1/Asw_min_per_s.to_cm2()
                if theta_m <= theta_0 :
                    theta_0 = theta_m
        
        if VEd_Pu.value() :
            if 0.5 * d.to_m() <= av.to_m() < 2 * d.to_m() :
                Asw = Area(1/theta_0 * 0.75 * av.to_cm(),'cm2')
                print("V'Edo = ",VEd0_prime.to_MN()," MN")
                if VEd0_prime.to_MN() > Asw.to_m2() * fyd * math.sin(alpha_rad) :
                    Asw_per_s = Area( VEd0_prime.to_MN() * 10**2 / (0.75 * av.to_m() * fyd *  math.sin(alpha_rad)) ,'cm2')
                    print("Asw/s = ",Asw_per_s.value()," cm²")
                    theta_0 = 1/Asw_per_s.to_cm2()
                    Asw_max_per_s = Area( 0.5 * nu_1 * fcd * math.sin(alpha_rad) * b.to_cm() / (fyd * (1 - math.cos(alpha))),'cm2')
                    print("Asw/s , max = ",Asw_max_per_s.value()," cm²")
                    theta_M = 1/Asw_max_per_s.to_cm2()
                    if theta_M > theta_0 :
                        raise Exception("Augmenter le coffrage")
                    else:
                        Asw_min_per_s = Area(0.08 * b.to_cm() * math.sin(alpha_rad) * math.sqrt(fck)/fyk,'cm2')
                        theta_m = 1/Asw_min_per_s.to_cm2()
                        if theta_m <= theta_0 :
                            theta_0 = theta_m
        
        diameters_arr = [8,10,12,14,16]
        phi_w = 8
        phi_1 = diametre_barre.to_mm()/3
        for i in diameters_arr:
            if i > phi_1:
                phi_w = Length(i,'mm')
                break
        
        Asw = Area(round(n * math.pi * phi_w.to_cm()**2 * 0.25, 2), 'cm2')
        s0 = Length(theta_0 * Asw.to_cm2(),'cm')
        if As2.value() == 0 :
            s1max = Length(round(0.75 * d.to_cm() * (1 + cotg_alpha),2), 'cm')
        else:
            s1max = Length(min(round(0.75 * d.to_cm() * (1 + cotg_alpha),2), round(15 * d.to_cm(),2)), 'cm')
        
        if s0.to_cm() > s1max.to_cm():
            s0 = s1max
        stmax = Length(min(round(0.75 * d.to_mm(),2), 600),'mm')
        
        st = Length(round((b.to_cm() - 2*(cnom.to_cm() + phi_w.to_cm() + diametre_barre.to_cm()/2))/n,2), 'cm' )
        if st.to_cm() > stmax.to_cm():
            st = stmax
            
        return{
            'Asw_max_per_s':round(Asw_max_per_s.to_cm2(),2),
            'Asw_min_per_s':round(Asw_min_per_s.to_cm2(),2),
            'Asw_per_s':round(Asw_per_s.to_cm2(),2),
            'Asw':round(Asw.to_cm2(), 2),
            'phi_w': round(phi_w.to_mm(),2),
            's0':round(s0.to_cm(),2),
            'st':round(st.to_cm(),2),
            'stmax':round(stmax.to_cm(),2)
        }        
        
armatures_V = calcul_aciers_effort_tranchant(
    b=Length(22,'cm'),
    h=Length(85,'cm'),
    cnom=Length(3,'cm'),
    diametre_barre=Length(25,'mm'),
    As1=Area(16.08,'cm2'),
    As2=Area(0,'cm2'),
    n=2,
    classe_acier="S500A",
    classe_ciment="42.5R",
    classe_beton='C25/30',
    t=28,
    NEd=Force(0),
    VEd_Pu= Force(0,'MN'),
    VEd_pu= Force(0.2929,'MN'),
    pu= ForceLineique(0.05857,'MN/m'),
    Pu= Force(0,'MN'),
    av=Length(0),
    nature_element="P",
    methode="Inclinaison des bielles"
)

print(armatures_V)
    