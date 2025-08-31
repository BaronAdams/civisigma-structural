from pathlib import Path
from typing import Literal
import math
import sys
# current_dir = Path(__file__).parent
# sys.path.append(str(current_dir.parent))
from artworks.modules.normes.eurocodes.EC2.materiaux import *
# sys.path.append(str(current_dir.parent.parent.parent.parent))
from artworks.utils.types import *
from artworks.modules.physique.grandeurs import *

def calcul_µab(fck: float, ductilite:Literal["A","B","C"]):
    if fck <= 50:
        if ductilite == "A": return 0.1019
        elif ductilite == "B": return 0.0561
        elif ductilite == "C": return 0.0387
    elif fck == 55:
        if ductilite == "A": return 0.0908
        elif ductilite == "B": return 0.0494
        elif ductilite == "C": return 0.0340
    elif fck == 60:
        if ductilite == "A": return 0.0846
        elif ductilite == "B": return 0.0458
        elif ductilite == "C": return 0.0314
    elif fck == 70:
        if ductilite == "A": return 0.0771
        elif ductilite == "B": return 0.0415
        elif ductilite == "C": return 0.0285
    elif fck == 80:
        if ductilite == "A": return 0.0723
        elif ductilite == "B": return 0.0388
        elif ductilite == "C": return 0.0265
    elif fck == 90:
        if ductilite == "A": return 0.0699
        elif ductilite == "B": return 0.0375
        elif ductilite == "C": return 0.0256

def calcul_A_B_(alpha_e:float, palier:Literal["I","H"]):
    if palier == "H":
        return 13 + 0.5/alpha_e, 1 + 6517/alpha_e
    else:
        return 13 - 5/alpha_e, -9 + 6855/alpha_e

def calcul_aciers_elu_palier_incline(b:Length, h:Length, cnom:Length, diametre_barre:Length, classe_beton:Concrete_Class, classe_acier: Steel_Class, classe_ciment:Cement_Class, RH:Literal["80%","50%"], ho:Length, t:int, MEd:Moment, Mser:Moment, type_ouvrage: Literal["P","B"], µ_lu=None):
    templ_str = """
        <div style="margin-left:90px;">
    """
    Es = 2e5
    Ec_eff = round(calcul_module_effectif_tangent(classe_beton, classe_ciment, RH, ho.to_m(), t),2)
    
    alpha_e = round(Es / Ec_eff,2)
    gamma = round(MEd.to_kNm() / Mser.to_kNm(),2)
    
    As2 = 0
    MTu = 0
    fck = calcul_resistance_caracteristique_compression(classe_beton, classe_ciment, t)
    fcm = calcul_resistance_moyenne_compression(fck,classe_ciment,t=28)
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
    fcu = round(neta * alpha_cc * fck / gamma_c ,2)
    fctm = calcul_resistance_traction_28j(classe_beton)
    fyk, ductilite = extract_steel_info(classe_acier)  
    fyd = round(fyk / gamma_s, 2)
    d = round(h.to_m() - cnom.to_m() - diametre_barre.to_m()/2,2)
    d_prime = round(cnom.to_m() + diametre_barre.to_m()/2,2)
    delta_prime = round(d_prime / d,2)
    # Préparer toutes les expressions contenant des \ en dehors des {}
    sign_fck_50 = r"<" if fck < 50 else r"\geq"
    fctm_formula = r"0.3 \times \left[f_{{ck}} \right]^{{2/3}}" if fck <= 50 else r"2.12 \log\left(1 + \frac{f_{{cm}}}{10} \right)"
    fctm_expr = fr"0.3 \times \left[{fck} \right]^{{2/3}}" if fck <= 50 else fr"2.12 \log\left(1 + \frac{{{fcm}}}{10} \right)"
    sign_ctm = r"\leq" if fck <= 50 else r">"

    templ_str += fr"""
        <div id="caracteristiques_materiaux" style="margin-bottom:70px;">
            <h2 style="color:gray; font-size:20px;">1. Caractéristiques des matériaux</h2>
            <div>
                <h2 style="font-size:20px;">1.1. Béton</h2>
                <p>
                    <b>La résistance caractéristique à la compression du béton : </b>
                    <p>$ f_{{ck}} = {fck} MPa {sign_fck_50}\ 50\,\text{{MPa}} \Rightarrow \begin{{cases}}
                        \lambda & \text{{= {lamda}}} \\
                        \eta & \text{{= {neta}}} \\
                    \end{{cases}} $<br></p>
                    
                    <b style="margin-top:30px;">La contrainte uniforme de compression du béton : </b>
                    <p>$ f_{{cu}} = \eta \cdot \alpha_{{cc}} \cdot \dfrac{{f_{{ck}}}}{{\gamma_c}} \Rightarrow f_{{cu}} = {neta} \cdot {alpha_cc} \cdot \dfrac{{{fck}}}{{{gamma_c}}} = {fcu}\ \text{{MPa}} $<br></p>

                    <b style="margin-top:30px;">La resistance à la traction du béton à 28 jours : </b>
                    <p>$ f_{{ck}} {sign_ctm} 50\,\text{{MPa}} \Rightarrow f_{{ctm}} = {fctm_formula} = {fctm_expr} = {fctm}\ \text{{MPa}} $<br></p>

                    <b style="margin-top:30px;">La contrainte limite de compression du béton à l’ELS : </b>
                    <p>$ \bar{{\sigma_c}} = k_3 \cdot f_{{ck}} \Rightarrow \bar{{\sigma_c}} = 0.6 \cdot {fck} = {round(0.6 * fck, 2)}\ \text{{MPa}} $</p>
                
                    <b style="margin-top:30px;">La module effectif tangent du béton : </b>
                    <p>$ E_{{c,eff}} = \dfrac{{E_{{cm}}(t_0)}}{{1 + \varphi\left( \infty , t_0 \right) }} \Rightarrow E_{{c,eff}} = {Ec_eff}MPa  $<br></p>
                </p>

                <h2 style="font-size:20px;">1.2. Aciers</h2>
                <p>
                    <b style="margin-top:30px;">La limite d'élasticité des aciers $ f_{{yd}}$: </b>
                    <p>$ f_{{yd}} = \dfrac{{f_{{yk}}}}{{\gamma_s}} \Rightarrow f_{{yd}} = \dfrac{{{fyk}}}{{{gamma_s}}} = {fyd}\ \text{{MPa}} $<br></p>
                    
                    <b style="margin-top:30px;">La contrainte limite de traction de l'acier à l’ELS : </b>
                    <p>$ \bar{{\sigma_s}} = k_3 \cdot f_{{yk}} \Rightarrow \bar{{\sigma_s}} = 0.8 \cdot {fyk} = {round(0.8 * fyk, 2)}\ \text{{MPa}} $</p>
                </p>
                
                <p style="margin-top:30px;">
                    <b>Le coefficient d'équivanlence $\alpha_e$ :</b>
                    <p>$\alpha_e = \dfrac{{E_s}}{{E_{{c,eff}} }} = \dfrac{{{Es}}}{{{Ec_eff}}} = {alpha_e} $</p>
                </p>
            </div>
        </div>

        <div id="sollicitations_de_flexion" style="margin-bottom:70px;">
            <h2 style="color:gray; font-size:20px;">2. Sollicitations de flexion</h2>
            <ul style="list-style-type:disc;">
                <li>À l'état limite ultime (ELU) : $M_{{Ed}} = {MEd.to_kNm()}$ kN·m</li>
                <li>À l'état limite de service (ELS) : $M_{{ser}} = {Mser.to_kNm()}$ kN·m</li>
                <li>Coefficient $\gamma$ : $\gamma = \dfrac{{M_{{Ed}}}}{{M_{{ser}}}} = \dfrac{{{MEd.to_kNm()}}}{{{Mser.to_kNm()}}} = {gamma}$</li>
            </ul>
        </div>
    """
    templ_str += fr"""
        <div id="calcul-armatures">
            <h2 style="color:gray; font-size:20px;">3.Calcul des armatures à l'ELU dans le cas du diagramme d'acier $\sigma - \varepsilon$ à palier incliné</h2>
                <div> 
    """
    µ_cu = round(MEd.to_MNm() / (b.to_m() * d**2 * fcu),4)
    A = round(75.3*fck - 189.8, 3)
    B = round(-5.6*fck + 874.5, 3)
    C = round(0.04*fck - 13, 3)
    K = round((A + B*alpha_e + C*alpha_e**2) * 10**-4, 3)
    templ_str += fr"""
        <b>Moment ultime réduit $\mu_{{cu}}$ : </b>
        <p>$ \mu_{{cu}} = \dfrac{{M_{{Ed}}}}{{b_w . d^2 . f_{{cu}} }} \Rightarrow $    $\mu_{{cu}} =  \dfrac{{{MEd.to_MNm()}}}{{{b.to_m()} \times {d}^2 \times {fcu}}} = {µ_cu} $</p>
        <p> $\begin{{cases}} 
            A = 75.3 \cdot f_{{ck}} - 189.8 \Rightarrow A = 75.3 \times {fck} - 189.8 = {A} \\ \
            B = -5.6 \cdot f_{{ck}} + 874.5 \Rightarrow B = -5.6 \times {fck} + 874.5 = {B} \\ \
            C = 0.04 \cdot f_{{ck}} - 13 \Rightarrow C = 0.04 \times {fck} - 13 = {C} \\ \
            K = \left( A + B \cdot \alpha_e + C \cdot \alpha_e^2 \right)  \cdot 10^{{-4}} \Rightarrow K = {K}
        \end{{cases}} $<br> </p>
    """
    
    if µ_lu == None :
        µ_lu = K * fck/((4.62 - 1.66*gamma)*fck + (165.69 - 79.62*gamma)) 
        µ_lu = round(µ_lu,4)

        templ_str += fr"""
            <p style="font-weight:bold; margin-top:40px;">Moment limite ultime réduit $\mu_{{lu}}$ : </p>
            <p>$ 
                \begin{{aligned}}
                \mu_{{lu}} & = K \cdot \dfrac{{fck}}{{(4.62 - 1.66 \cdot \gamma) \cdot f_{{ck}} + (165.69 - 79.62 \cdot \gamma)}}  \\ \
                           & = {K} \times \dfrac{{{fck}}}{{(4.62 - 1.66 \times {gamma}) \times {fck} + (165.69 - 79.62 \times {gamma})}}  \\ \
                \mu_{{lu}} & = {µ_lu} 
                \end{{aligned}}  
            $</p>
        """
    if µ_cu <= µ_lu :
        As2 = 0
        sigma_s1e = 1
        templ_str += fr"""
            <p>$\mu_{{cu}} = {µ_cu} \leq \mu_{{lu}} = {µ_lu} \Rightarrow \text{{Pas besoin d\'armatures comprimés, donc A_{{s2}} = 0, \sigma_{{s1,e}} = 1 $}}</p>
        """
    else:
        # Mlu en 10^-3 x kN.m
        Mlu = round(µ_lu * b.to_m() * fcu * d**2, 3)
        A_, B_ = calcul_A_B_(alpha_e, "I")
        A_, B_ = round(A_,3), round(B_,3) 
        sigma_s1e = round((A_ * fck + B_) - 0.6 * alpha_e * gamma * fck, 2)
        sigma_s2e = round(0.6 * alpha_e * gamma * fck - delta_prime * (A_ * fck + B_),2)
        As2 = round((MEd.to_MNm() - Mlu)* 10**4 /((d - d_prime)*sigma_s2e),2)
        templ_str += fr"""
            <p style="font-weight:bold; margin-top:35px;">$\mu_{{cu}} = {µ_cu} > \mu_{{lu}} = {µ_lu}$ </p>
            <p style="font-weight:bold; margin-top:20px;">Moment limite ultime $M_{{lu}}$ : </p>
            <p>$M_{{lu}} = \mu_{{lu}} \cdot b_w \cdot f_{{cu}} \cdot d^2 \Rightarrow  M_{{lu}} = {µ_lu} \times {b.to_m()} \times {fcu} \times {d}^2 = {Mlu} MN.m $</p>
            <p>$A = 13 - \dfrac{{5}}{{\alpha_e}}, B = -9 + \dfrac{{6855}}{{\alpha_e}} \Rightarrow A = 13 - \dfrac{{5}}{{{alpha_e}}} = {A_}, B = -9 + \dfrac{{6855}}{{{alpha_e}}} = {B_}  $</p>
            <p style="font-weight:bold; margin-top:40px;">Contrainte équivalente des aciers tendus à l'ELU $\sigma_{{s1,e}}$ : </p>
            <p>$
                \begin{{aligned}}
                    \sigma_{{s1,e}} & = \left( A \cdot f_{{ck}} + B \right) - 0.6 . \alpha_e . \gamma . f_{{ck}}  \\ \
                            & = \left( {A_} \times {fck} + {B_} \right) - 0.6 \times {alpha_e} \times {gamma} \times {fck}  \\ \
                    \sigma_{{s1,e}} & = {sigma_s1e} MPa 
                \end{{aligned}} 
            $</p> 
            <p style="font-weight:bold; margin-top:40px;">Contrainte équivalente des aciers comprimés à l'ELU $\sigma_{{s2,e}}$ : </p>
            <p>$
                \begin{{aligned}}
                    \sigma_{{s2,e}} & = -\delta^{{'}} \left( A \cdot f_{{ck}} + B \right) + 0.6 . \alpha_e . \gamma . f_{{ck}}  \\ \
                            & = {delta_prime} \left( {A_} \times {fck} + {B_} \right) + 0.6 \times {alpha_e} \times {gamma} \times {fck}  \\ \
                    \sigma_{{s2,e}} & = {sigma_s2e} MPa 
                \end{{aligned}} 
            $</p>
            <p style="font-weight:bold; margin-top:40px;">La section théorique d'aciers comprimés vaut donc :  </p>
            <p>$ A_{{s2}} = \dfrac{{M_{{Ed}} - M_{{lu}} }}{{ \left(d - d^{{'}} \right) \cdot \sigma_{{s2,e}} }}  \Rightarrow $ <span style="padding:15px; border:2px solid black;">$ A_{{s2}} = \dfrac{{{MEd.to_MNm()} - {Mlu} }}{{ \left({d} - {d_prime} \right) \times 10^{{-4}} \times {sigma_s2e} }} = {As2} cm^2 $</span></p> 
            <p>On a donc : $ \Rightarrow \mu_{{cu}} = \mu_{{lu}} = {µ_lu}, M_{{Ed}} = M_{{lu}} = {Mlu} MN.m  $</p>
        """
        µ_cu = µ_lu
        MEd = Moment(Mlu,'MN.m')
        
    alpha_u = round((1 - math.sqrt(1 - 2 * µ_cu)) * 1/lamda, 4)
    templ_str += fr"""
        <p style="font-weight:bold; margin-top:40px;">Hauteur relative de l'axe neutre à l'ELU  : </p>
        <p>$\Rightarrow \alpha_u = \dfrac{{1}}{{\lambda}} \left[ 1 - \sqrt{{1 - 2 \cdot \mu_{{cu}}}} \right] \Rightarrow  $ $\alpha_u = \dfrac{{1}}{{{lamda}}} \left[ 1 - \sqrt{{1 - 2 \times {µ_cu}}} \right] = {alpha_u} $</p>
    """
    µ_ab = calcul_µab(fck,ductilite)
    templ_str += fr""" 
        <p>Aciers {classe_acier} et $f_{{ck}} = {fck} \Rightarrow $ le moment frontière reduit $\mu_{{AB}} = {µ_ab} $  </p>
    """
    if µ_cu <= µ_ab:
        pivot = "A"
        εs1 = round(calcul_ε_ud(ductilite),4)
        templ_str += fr"""
            <p>$\mu_{{cu}} \leq \mu_{{AB}} \Rightarrow {µ_cu} \leq {µ_ab}  \Rightarrow $ Pivot A </p>
            <p>La classe de ductilité d'acier est {ductilite}, donc l'allongement des aciers tendus $\varepsilon_{{s1}} = {εs1} $</p>
        """
    else:
        pivot = "B"
        εc = round(calcul_ε_cu(fck),4)
        εs1 = round(εc * (1 - alpha_u)/alpha_u, 4)
        templ_str += fr"""
            <p>$\mu_{{cu}} > \mu_{{AB}} \Rightarrow {µ_cu} > {µ_ab}  \Rightarrow $ Pivot B $ \Rightarrow \varepsilon_{{c}} = \varepsilon_{{cu2}} = \varepsilon_{{cu3}} ={εc}  $</p>
            <p>L'allongement des aciers tendus $\varepsilon_{{s1}} = \varepsilon_{{c}} \dfrac{{1 - \alpha_u }}{{\alpha_u }} \Rightarrow \varepsilon_{{s1}} = {εc} \times \dfrac{{1 - {alpha_u} }}{{{alpha_u} }} = {εs1} $</p>
        """
    
    ε_yd = round(fyd/Es,4)
    templ_str += fr"""
        <p style="margin-top:40px;">Soit $\varepsilon_{{yd}} $ <b>l'allongement des aciers tendus</b> lorsque $\sigma_s = f_{{yd}} $ </p>
        <p>$\varepsilon_{{yd}} = \dfrac{{f_{{yd}} }}{{E_s}} \Rightarrow \varepsilon_{{yd}} = \dfrac{{{fyd}}}{{2.10^5}} = {ε_yd} $</p>
    """
    
    if εs1 <= ε_yd:
        sigma_s1 = round(Es * εs1, 2)
        templ_str += fr"""
            <p style="margin-top:40px;">On a $\varepsilon_{{s1}} = {εs1} \leq \varepsilon_{{yd}} = {ε_yd} $. La contrainte dans les aciers tendus donne :</p>
            <p>$\sigma_{{s1}} = E_s \cdot \varepsilon_{{s1}} \Rightarrow sigma_{{s1}} = 2.10^5 \times {εs1} = {sigma_s1} MPa $</p>
        """
    else:
        if ductilite == "A": 
            sigma_s1 = round(432.71 + 952.38*εs1, 2)
            templ_str += fr"""
                <p style="margin-top:40px;">On a $\varepsilon_{{s1}} = {εs1} > \varepsilon_{{yd}} = {ε_yd} $. <b>La contrainte dans les aciers tendus donne :</b></p>
                <p>Pour des aciers du ductililté A, $\sigma_{{s1}} = 432.71 + 952.38 . \varepsilon_{{s1}}$</p>
                <p>$ \Rightarrow$ <b style="text-decoration:underline; text-underline-offset:5px; margin-right:10px;">A.N :</b> $\sigma_{{s1}} = 432.71 + 952.38 \times {εs1} = {sigma_s1} MPa $</p>
            """
        elif ductilite == "B": 
            sigma_s1 = round(433.20 + 727.27*εs1,2)
            templ_str += fr"""
                <p style="margin-top:40px;">On a $\varepsilon_{{s1}} = {εs1} > \varepsilon_{{yd}} = {ε_yd} $. <b>La contrainte dans les aciers tendus donne :</b></p>
                <p>Pour des aciers du ductililté B, $\sigma_{{s1}} = 433.20 + 727.27 . \varepsilon_{{s1}} $</p>
                <p>$ \Rightarrow$ <b style="text-decoration:underline; text-underline-offset:5px; margin-right:10px;">A.N :</b> $\sigma_{{s1}} = 433.20 + 727.27 \times {εs1} = {sigma_s1} MPa $</p>
            """
        elif ductilite == "C": 
            sigma_s1 = round(432.84 + 895.52*εs1,2)
            templ_str += fr"""
                <p style="margin-top:40px;">On a $\varepsilon_{{s1}} = {εs1} > \varepsilon_{{yd}} = {ε_yd} $. <b>La contrainte dans les aciers tendus donne :</b></p>
                <p>Pour des aciers du ductililté C, $\sigma_{{s1}} = 432.84 + 895.52 . \varepsilon_{{s1}} $</p>
                <p>$ \Rightarrow$ <b style="text-decoration:underline; text-underline-offset:5px; margin-right:10px;">A.N :</b> $\sigma_{{s1}} = 432.84 + 895.52 \times {εs1} = {sigma_s1} MPa $</p>
            """
        
    if µ_cu <= 0.225 :
        zc = round(d * (1 - 0.6*µ_cu),3)
        templ_str += fr"""
            <p style="margin-top:40px;">On a $\mu_{{cu}} = {µ_cu} \leq 0.225 $.D'où le bras de levier de la resultante des contraintes de compression du béton par rapport aux aciers tendus à l'ELU est exprimée par :</p>
            <p>$z_c = d\left( 1 - 0.6.\mu_{{cu}} \right)  \Rightarrow z_c = {d} \left( 1 - 0.6 \times {µ_cu} \right) = {zc} m $</p>
        """
    else:
        zc = round(d * (1 - lamda*alpha_u/2),3)
        templ_str += fr"""
            <p style="margin-top:40px;">On a $\mu_{{cu}} = {µ_cu} > 0.225 $. D'où le bras de levier de la resultante des contraintes de compression du béton par rapport aux aciers tendus à l'ELU est exprimée par :</p>
            <p>$z_c = d\left( 1 - \dfrac{{\lambda}}{{2}}\alpha_{{u}} \right)  \Rightarrow z_c = {d} \left( 1 - \dfrac{{{lamda}}}{{2}}{alpha_u} \right) = {zc} m $</p>
        """
    
    if As2 :
        As1_u = round(MEd.to_MNm() * 10**4/(zc * sigma_s1)  + As2 * (sigma_s2e / sigma_s1e),2)
        templ_str += fr"""
            <p style="font-weight:bold; margin-top:40px;">La section d'aciers en zone tendue est donné par :</p>
            <p>$A_{{s1,u}} = \dfrac{{M_{{Ed}}}}{{z_c . \sigma_{{s1}} }} + A_{{s2}}\dfrac{{\sigma_{{s2,e}}}}{{\sigma_{{s1,e}}}}   \Rightarrow $ <span style="padding:15px; border:2px solid black;">$ A_{{s1,u}} = \dfrac{{{MEd.to_MNm()}}}{{{zc} \times {sigma_s1} }} 10^4 + {As2}\dfrac{{{sigma_s2e}}}{{{sigma_s1e}}} = {As1_u} cm^2  $</span></p>
        """
    else:
        As1_u = round(MEd.to_MNm() * 10**4/(zc * sigma_s1) ,2)
        templ_str += fr"""
            <p style="font-weight:bold; margin-top:40px;">La section d'aciers en zone tendue est donné par :</p>
            <p>$A_{{s1,u}} = \dfrac{{M_Ed}}{{z_c . \sigma_{{s1}} }}   \Rightarrow $ <span style="padding:15px; border:2px solid black;">$ A_{{s1,u}} = \dfrac{{{MEd.to_MNm()}}}{{{zc} \times {sigma_s1} }} 10^4 = {As1_u} cm^2  $</span></p>
        """
    
    d = Length(d)
    fct_eff = round(max(fctm * (1.6 - h.to_mm()/1000), fctm),2)
    As_min = round(max(0.26  * fct_eff/fyk * b.to_cm() * d.to_cm(), 0.0013 * b.to_cm() * d.to_cm()),2)
    As_max = round(0.04 * b.to_cm() * d.to_cm(),2)
    templ_str += fr"""
        <p style="margin-top:40px;">Soit $f_{{ct,eff}}$ la resistance effective à la traction, et $f_{{ctm,fl}}$ la résistance de fluage à la traction :</p>
        <p>$f_{{ct,eff}} = Max\begin{{cases}}
                        \left(1.6 - \dfrac{{h}}{{1000}} \right) f_{{ctm}} & = \left(1.6 - \dfrac{{{h.to_mm()}}}{{1000}} \right) {fctm} = {round(fctm * (1.6 - h.to_mm()/1000),2)} MPa  \\
                        f_{{ctm}} & = {fctm} MPa
                    \end{{cases}} 
            = {fct_eff} MPa
        $</p>
        <p style="font-weight:bold; margin-top:20px;">La section d'acier minimale est donnée par :</p>
        <p>$A_{{s,min}}  = Max\begin{{cases}}
                        0.26 \dfrac{{ f_{{ct,eff}} }}{{f_{{yk}} }} b_t . d & = 0.26 \dfrac{{{fct_eff}}}{{{fyk}}} \times {b.to_cm()} \times {d.to_cm()} = {round(0.26  * fct_eff/fyk * b.to_cm() * d.to_cm(),2)} cm^2  \\
                        0.0013 . b_t. d & = 0.0013 \times {b.to_cm()} \times {d.to_cm()} = {round(0.0013 * b.to_cm() * d.to_cm(),2)} cm^2
                    \end{{cases}} 
            = {As_min} cm^2
        $</p>
    """
    if As1_u < As_min :
        templ_str += fr"""
            <p style="margin-top:40px;">On a $ A_{{s1,u}} = {As1_u} cm^2 < A_{{s,min}} = {As1_u} cm^2 $, donc on va prendre :  <span style="padding:15px; border:2px solid black;">$A_{{s1,u}} = A_{{s,min}} = {As_min} cm^2 $</span></p>
        """
    else:
        templ_str += fr"""
            <p style="margin-top:40px;">On a $ A_{{s1,u}} = {As1_u} cm^2 \geq A_{{s,min}} = {As_min} cm^2 $ <b>(OK)</b></p>
        """
    templ_str += fr"""
        <p style="font-weight:bold; margin-top:20px;">La section d'acier maximale est donnée par :</p>
        <p>$A_{{s,max}} = 0.04 . A_c = 0.04 \times {round(b.to_cm() * h.to_cm(),2)} = {As_max}cm^2 $</p> 
    """
    if As1_u + As2 > As_max :
        templ_str += fr"""
            <p style="margin-top:40px;">On a $ A_{{s1,u}} + A_{{s2}}  = {round(As1_u + As2,2)} cm^2 > A_{{s,max}} = {As_max} cm^2 \Rightarrow $ <b>il faudra augmenter la section du coffrage</b></p>
        """
    else:
        templ_str += fr"""
            <p style="margin-top:40px;">On a $ A_{{s1,u}} + A_{{s2}}  = {round(As1_u + As2,2)} cm^2 \leq A_{{s,max}} = {As_max} cm^2 \Rightarrow $ <b>OK</b></p>
        """
    templ_str += fr"""
            </div>
        </div> 
    </div> """
    return{
        'As1_u':As1_u,
        'As2':As2,
        'As_min':As_min,
        'As_max':As_max,
        'sigma_s1e':sigma_s1e,
        'alpha_u':alpha_u,
        'templ_str':templ_str
    }

def calcul_aciers_elu_palier_horizontal(b:Length, h:Length, cnom:Length, diametre_barre:Length, classe_beton:Concrete_Class, classe_acier: Steel_Class, classe_ciment:Cement_Class, RH:Literal["80%","50%"], ho:Length, t:int, MEd:Moment, Mser:Moment, type_ouvrage: Literal["P","B"], µ_lu=None):
    templ_str = """
        <div style="margin-left:90px;">
    """
    Es = 2e5
    Ec_eff = calcul_module_effectif_tangent(classe_beton, classe_ciment, RH, ho.to_m(), t)
    
    alpha_e = round(Es / Ec_eff,2)
    gamma = round(MEd.to_MNm() / Mser.to_MNm(),2)
    
    As2 = 0
    MTu = 0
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
    fcu = round(neta * alpha_cc * fck / gamma_c, 2 )
    fctm = calcul_resistance_traction_28j(classe_beton)
    fyk, ductilite = extract_steel_info(classe_acier) 
    fcm = calcul_resistance_moyenne_compression(fck,classe_ciment,t=28) 
    fyd = round(fyk / gamma_s,2)
    d = round(h.to_m() - cnom.to_m(),2)
    d_prime = round(cnom.to_m() + diametre_barre.to_m()/2, 2)
    delta_prime = d_prime / d
    # Préparer toutes les expressions contenant des \ en dehors des {}
    sign_fck_50 = r"<" if fck < 50 else r"\geq"
    fctm_formula = r"0.3 \times \left[f_{{ck}} \right]^{{2/3}}" if fck <= 50 else r"2.12 \log\left(1 + \frac{f_{{cm}}}{10} \right)"
    fctm_expr = fr"0.3 \times \left[{fck} \right]^{{2/3}}" if fck <= 50 else fr"2.12 \log\left(1 + \frac{{{fcm}}}{10} \right)"
    sign_ctm = r"\leq" if fck <= 50 else r">"

    templ_str += fr"""
        <div id="caracteristiques_materiaux" style="margin-bottom:70px;">
            <h2 style="color:gray; font-size:20px;">1. Caractéristiques des matériaux</h2>
            <div>
                <h2 style="font-size:20px;">1.1. Béton</h2>
                <p>
                    <b>La résistance caractéristique à la compression du béton : </b>
                    <p>$ f_{{ck}} = {fck} MPa {sign_fck_50}\ 50\,\text{{MPa}} \Rightarrow \begin{{cases}}
                        \lambda & \text{{= {lamda}}} \\
                        \eta & \text{{= {neta}}} \\
                    \end{{cases}} $<br></p>
                    
                    <b style="margin-top:30px;">La contrainte uniforme de compression du béton : </b>
                    <p>$ f_{{cu}} = \eta \cdot \alpha_{{cc}} \cdot \dfrac{{f_{{ck}}}}{{\gamma_c}} \Rightarrow f_{{cu}} = {neta} \cdot {alpha_cc} \cdot \dfrac{{{fck}}}{{{gamma_c}}} = {fcu}\ \text{{MPa}} $<br></p>

                    <b style="margin-top:30px;">La resistance à la traction du béton à 28 jours : </b>
                    <p>$ f_{{ck}} {sign_ctm} 50\,\text{{MPa}} \Rightarrow f_{{ctm}} = {fctm_formula} = {fctm_expr} = {fctm}\ \text{{MPa}} $<br></p>

                    <b style="margin-top:30px;">La contrainte limite de compression du béton à l’ELS : </b>
                    <p>$ \bar{{\sigma_c}} = k_3 \cdot f_{{ck}} \Rightarrow \bar{{\sigma_c}} = 0.6 \cdot {fck} = {round(0.6 * fck, 2)}\ \text{{MPa}} $</p>
                
                    <b style="margin-top:30px;">La module effectif tangent du béton : </b>
                    <p>$ E_{{c,eff}} = \dfrac{{E_{{cm}}(t_0)}}{{1 + \varphi\left( \infty , t_0 \right) }} \Rightarrow E_{{c,eff}} = {Ec_eff}MPa  $<br></p>
                </p>

                <h2 style="font-size:20px;">1.2. Aciers</h2>
                <p>
                    <b style="margin-top:30px;">La limite d'élasticité des aciers $ f_{{yd}}$: </b>
                    <p>$ f_{{yd}} = \dfrac{{f_{{yk}}}}{{\gamma_s}} \Rightarrow f_{{yd}} = \dfrac{{{fyk}}}{{{gamma_s}}} = {fyd}\ \text{{MPa}} $<br></p>
                    
                    <b style="margin-top:30px;">La contrainte limite de traction de l'acier à l’ELS : </b>
                    <p>$ \bar{{\sigma_s}} = k_3 \cdot f_{{yk}} \Rightarrow \bar{{\sigma_s}} = 0.8 \cdot {fyk} = {round(0.8 * fyk, 2)}\ \text{{MPa}} $</p>
                </p>
                
                <p style="margin-top:30px;">
                    <b>Le coefficient d'équivanlence $\alpha_e$ :</b>
                    <p>$\alpha_e = \dfrac{{E_s}}{{E_{{c,eff}} }} = \dfrac{{{Es}}}{{{Ec_eff}}} = {alpha_e} $</p>
                </p>
            </div>
        </div>

        <div id="sollicitations_de_flexion" style="margin-bottom:70px;">
            <h2 style="color:gray; font-size:20px;">2. Sollicitations de flexion</h2>
            <ul style="list-style-type:disc;">
                <li>À l'état limite ultime (ELU) : $M_{{Ed}} = {MEd.to_kNm()}$ kN·m</li>
                <li>À l'état limite de service (ELS) : $M_{{ser}} = {Mser.to_kNm()}$ kN·m</li>
                <li>Coefficient $\gamma$ : $\gamma = \dfrac{{M_{{Ed}}}}{{M_{{ser}}}} = \dfrac{{{MEd.to_kNm()}}}{{{Mser.to_kNm()}}} = {gamma}$</li>
            </ul>
        </div>
    """
    templ_str += fr"""
        <div id="calcul-armatures">
            <h2 style="color:gray; font-size:20px;">3.Calcul des armatures à l'ELU dans le cas du diagramme d'acier $\sigma - \varepsilon$ à palier horizontal</h2>
                <div> 
    """
    
    µ_cu = MEd.to_MNm() / (b.to_m() * d**2 * fcu)
    A = round(71.2*fck + 108, 3)
    B = round(-5.2*fck + 847.4, 3)
    C = round(0.03*fck - 12.5, 3)
    K = round((A + B*alpha_e + C*alpha_e**2) * 10**-4, 3)
    templ_str += fr"""
        <b>Moment ultime réduit $\mu_{{cu}}$ : </b>
        <p>$ \mu_{{cu}} = \dfrac{{M_{{Ed}}}}{{b_w . d^2 . f_{{cu}} }} \Rightarrow $    $\mu_{{cu}} =  \dfrac{{{MEd.to_MNm()}}}{{{b.to_m()} \times {d}^2 \times {fcu}}} = {µ_cu} $</p>
        <p> $\begin{{cases}} 
            A = 71.2 \cdot f_{{ck}} + 108 \Rightarrow A = 71.2 \times {fck} + 108 = {A} \\ \
            B = -5.2 \cdot f_{{ck}} + 847.4 \Rightarrow B = -5.2 \times {fck} + 847.4 = {B} \\ \
            C = 0.03 \cdot f_{{ck}} - 12.5 \Rightarrow C = 0.03 \times {fck} - 12.5 = {C} \\ \
            K = \left( A + B \cdot \alpha_e + C \cdot \alpha_e^2 \right)  \cdot 10^{{-4}} \Rightarrow K = {K}
        \end{{cases}} $<br> </p>
        """
    
    if µ_lu == None:
        µ_lu = K * fck/((4.69 - 1.70*gamma)*fck + (159.9 - 76.20*gamma)) 
        µ_lu = round(µ_lu,4)
        templ_str += fr"""
            <p style="font-weight:bold; margin-top:40px;">Moment limite ultime réduit $\mu_{{lu}}$ : </p>
            <p>$ 
                \begin{{aligned}}
                \mu_{{lu}} & = K \cdot \dfrac{{fck}}{{(4.69 - 1.70 \cdot \gamma) \cdot f_{{ck}} + (159.9 - 76.20 \cdot \gamma)}}  \\ \
                           & = {K} \times \dfrac{{{fck}}}{{(4.69 - 1.70 \times {gamma}) \times {fck} + (159.9 - 76.20 \times {gamma})}}  \\ \
                \mu_{{lu}} & = {µ_lu} 
                \end{{aligned}}  
            $</p>
        """
    
    if µ_cu <= µ_lu :
        As2 = 0
        sigma_s1e = 1
        templ_str += fr"""
            <p>$\mu_{{cu}} = {µ_cu} \leq \mu_{{lu}} = {µ_lu} \Rightarrow \text{{Pas besoin d\'armatures comprimés, donc A_{{s2}} = 0, \sigma_{{s1,e}} = 1 $}}</p>
        """
    else:
        # Mlu en 10^-3 x kN.m
        Mlu = round(µ_lu * b.to_m() * fcu * d**2,3)
        A_, B_ = calcul_A_B_(alpha_e, "H")
        A_,B_ = round(A_,3), round(B_,3)
        sigma_s1e = round((A_ * fck + B_) - 0.6 * alpha_e * gamma * fck, 2)
        sigma_s2e = round(0.6 * alpha_e * gamma * fck - delta_prime * (A_ * fck + B_),2)
        As2 = round((MEd.to_MNm() - Mlu)* 10**4 /((d - d_prime)*sigma_s2e),2)
        templ_str += fr"""
            <p style="font-weight:bold; margin-top:35px;">$\mu_{{cu}} = {µ_cu} > \mu_{{lu}} = {µ_lu}$ </p>
            <p style="font-weight:bold; margin-top:20px;">Moment limite ultime $M_{{lu}}$ : </p>
            <p>$M_{{lu}} = \mu_{{lu}} \cdot b_w \cdot f_{{cu}} \cdot d^2 \Rightarrow  M_{{lu}} = {µ_lu} \times {b.to_m()} \times {fcu} \times {d}^2 = {Mlu} MN.m $</p>
            <p>$A = 13 + \dfrac{{0.5}}{{\alpha_e}}, B = 1 + \dfrac{{6517}}{{\alpha_e}} \Rightarrow A = 13 + \dfrac{{0.5}}{{{alpha_e}}} = {A_}, B = 1 + \dfrac{{6517}}{{{alpha_e}}} = {B_}  $</p>
            <p style="font-weight:bold; margin-top:40px;">Contrainte équivalente des aciers tendus à l'ELU $\sigma_{{s1,e}}$ : </p>
            <p>$
                \begin{{aligned}}
                    \sigma_{{s1,e}} & = \left( A \cdot f_{{ck}} + B \right) - 0.6 . \alpha_e . \gamma . f_{{ck}}  \\ \
                            & = \left( {A_} \times {fck} + {B_} \right) - 0.6 \times {alpha_e} \times {gamma} \times {fck}  \\ \
                    \sigma_{{s1,e}} & = {sigma_s1e} MPa 
                \end{{aligned}} 
            $</p> 
            <p style="font-weight:bold; margin-top:40px;">Contrainte équivalente des aciers comprimés à l'ELU $\sigma_{{s2,e}}$ : </p>
            <p>$
                \begin{{aligned}}
                    \sigma_{{s2,e}} & = -\delta^{{'}} \left( A \cdot f_{{ck}} + B \right) + 0.6 . \alpha_e . \gamma . f_{{ck}}  \\ \
                            & = {delta_prime} \left( {A_} \times {fck} + {B_} \right) + 0.6 \times {alpha_e} \times {gamma} \times {fck}  \\ \
                    \sigma_{{s2,e}} & = {sigma_s2e} MPa 
                \end{{aligned}} 
            $</p>
            <p style="font-weight:bold; margin-top:40px;">La section théorique d'aciers comprimés vaut donc :  </p>
            <p>$ A_{{s2}} = \dfrac{{M_{{Ed}} - M_{{lu}} }}{{ \left(d - d^{{'}} \right) \cdot \sigma_{{s2,e}} }}  \Rightarrow $ <span style="padding:15px; border:2px solid black;">$ A_{{s2}} = \dfrac{{{MEd.to_MNm()} - {Mlu} }}{{ \left({d} - {d_prime} \right) \times 10^{{-4}} \times {sigma_s2e} }} = {As2} cm^2 $</span></p> 
            <p>On a donc : $ \Rightarrow \mu_{{cu}} = \mu_{{lu}} = {µ_lu}, M_{{Ed}} = M_{{lu}} = {Mlu} MN.m  $</p>
        """
        µ_cu = µ_lu
        MEd = Moment(Mlu,'MN.m')
        
        
    alpha_u = round((1 - math.sqrt(1 - 2 * µ_cu)) * 1/lamda, 4)
    templ_str += fr"""
        <p style="font-weight:bold; margin-top:40px;">Hauteur relative de l'axe neutre à l'ELU  : </p>
        <p>$\Rightarrow \alpha_u = \dfrac{{1}}{{\lambda}} \left[ 1 - \sqrt{{1 - 2 \cdot \mu_{{cu}}}} \right] \Rightarrow  $ $\alpha_u = \dfrac{{1}}{{{lamda}}} \left[ 1 - \sqrt{{1 - 2 \times {µ_cu}}} \right] = {alpha_u} $</p>
        <p>Pour les aciers dont le diagramme de palier est incliné, le dimensionnement se fait au <b>pivot B</b></p> 
    """
    pivot = "B"
    
    sigma_s1 = fyd
    templ_str += fr"""
        <p style="margin-top:40px;"><b>La contrainte dans les aciers tendus $\sigma_{{s1}} = f_{{yd}} \Rightarrow \sigma_{{s1}} = {fyd}MPa $</b></p>
    """

    if µ_cu <= 0.225 :
        zc = round(d * (1 - 0.6*µ_cu),3)
        templ_str += fr"""
            <p style="margin-top:40px;">On a $\mu_{{cu}} = {µ_cu} \leq 0.225 $.D'où le bras de levier de la resultante des contraintes de compression du béton par rapport aux aciers tendus à l'ELU est exprimée par :</p>
            <p>$z_c = d\left( 1 - 0.6.\mu_{{cu}} \right)  \Rightarrow z_c = {d} \left( 1 - 0.6 \times {µ_cu} \right) = {zc} m $</p>
        """
    else:
        zc = round(d * (1 - lamda*alpha_u/2),3)
        templ_str += fr"""
            <p style="margin-top:40px;">On a $\mu_{{cu}} = {µ_cu} > 0.225 $. D'où le bras de levier de la resultante des contraintes de compression du béton par rapport aux aciers tendus à l'ELU est exprimée par :</p>
            <p>$z_c = d\left( 1 - \dfrac{{\lambda}}{{2}}\alpha_{{u}} \right)  \Rightarrow z_c = {d} \left( 1 - \dfrac{{{lamda}}}{{2}}{alpha_u} \right) = {zc} m $</p>
        """
    
    if As2 :
        As1_u = round(MEd.to_MNm() * 10**4/(zc * sigma_s1)  + As2 * (sigma_s2e / sigma_s1e),2)
        templ_str += fr"""
            <p style="font-weight:bold; margin-top:40px;">La section d'aciers en zone tendue est donné par :</p>
            <p>$A_{{s1,u}} = \dfrac{{M_{{Ed}}}}{{z_c . \sigma_{{s1}} }} + A_{{s2}}\dfrac{{\sigma_{{s2,e}}}}{{\sigma_{{s1,e}}}}   \Rightarrow $ <span style="padding:15px; border:2px solid black;">$ A_{{s1,u}} = \dfrac{{{MEd.to_MNm()}}}{{{zc} \times {sigma_s1} }} 10^4 + {As2}\dfrac{{{sigma_s2e}}}{{{sigma_s1e}}} = {As1_u} cm^2  $</span></p>
        """
    else:
        As1_u = round(MEd.to_MNm() * 10**4/(zc * sigma_s1) ,2)
        templ_str += fr"""
            <p style="font-weight:bold; margin-top:40px;">La section d'aciers en zone tendue est donné par :</p>
            <p>$A_{{s1,u}} = \dfrac{{M_Ed}}{{z_c . \sigma_{{s1}} }}   \Rightarrow $ <span style="padding:15px; border:2px solid black;">$ A_{{s1,u}} = \dfrac{{{MEd.to_MNm()}}}{{{zc} \times {sigma_s1} }} 10^4 = {As1_u} cm^2  $</span></p>
        """
    
    d = Length(d)
    fct_eff = round(max(fctm * (1.6 - h.to_mm()/1000), fctm),2)
    As_min = round(max(0.26  * fct_eff/fyk * b.to_cm() * d.to_cm(), 0.0013 * b.to_cm() * d.to_cm()),2)
    As_max = round(0.04 * b.to_cm() * d.to_cm(),2)
    templ_str += fr"""
        <p style="margin-top:40px;">Soit $f_{{ct,eff}}$ la resistance effective à la traction, et $f_{{ctm,fl}}$ la résistance de fluage à la traction :</p>
        <p>$f_{{ct,eff}} = Max\begin{{cases}}
                        \left(1.6 - \dfrac{{h}}{{1000}} \right) f_{{ctm}} & = \left(1.6 - \dfrac{{{h.to_mm()}}}{{1000}} \right) {fctm} = {round(fctm * (1.6 - h.to_mm()/1000),2)} MPa  \\
                        f_{{ctm}} & = {fctm} MPa
                    \end{{cases}} 
            = {fct_eff} MPa
        $</p>
        <p style="font-weight:bold; margin-top:20px;">La section d'acier minimale est donnée par :</p>
        <p>$A_{{s,min}}  = Max\begin{{cases}}
                        0.26 \dfrac{{ f_{{ct,eff}} }}{{f_{{yk}} }} b_t . d & = 0.26 \dfrac{{{fct_eff}}}{{{fyk}}} \times {b.to_cm()} \times {d.to_cm()} = {round(0.26  * fct_eff/fyk * b.to_cm() * d.to_cm(),2)} cm^2  \\
                        0.0013 . b_t. d & = 0.0013 \times {b.to_cm()} \times {d.to_cm()} = {round(0.0013 * b.to_cm() * d.to_cm(),2)} cm^2
                    \end{{cases}} 
            = {As_min} cm^2
        $</p>
    """
    if As1_u < As_min :
        templ_str += fr"""
            <p style="margin-top:40px;">On a $ A_{{s1,u}} = {As1_u} cm^2 < A_{{s,min}} = {As1_u} cm^2 $, donc on va prendre :  <span style="padding:15px; border:2px solid black;">$A_{{s1,u}} = A_{{s,min}} = {As_min} cm^2 $</span></p>
        """
    else:
        templ_str += fr"""
            <p style="margin-top:40px;">On a $ A_{{s1,u}} = {As1_u} cm^2 \geq A_{{s,min}} = {As_min} cm^2 $ <b>(OK)</b></p>
        """
    templ_str += fr"""
        <p style="font-weight:bold; margin-top:20px;">La section d'acier maximale est donnée par :</p>
        <p>$A_{{s,max}} = 0.04 . A_c = 0.04 \times {round(b.to_cm() * h.to_cm(),2)} = {As_max}cm^2 $</p> 
    """
    if As1_u + As2 > As_max :
        templ_str += fr"""
            <p style="margin-top:40px;">On a $ A_{{s1,u}} + A_{{s2}}  = {round(As1_u + As2,2)} cm^2 > A_{{s,max}} = {As_max} cm^2 \Rightarrow $ <b>il faudra augmenter la section du coffrage</b></p>
        """
    else:
        templ_str += fr"""
            <p style="margin-top:40px;">On a $ A_{{s1,u}} + A_{{s2}}  = {round(As1_u + As2,2)} cm^2 \leq A_{{s,max}} = {As_max} cm^2 \Rightarrow $ <b>OK</b></p>
        """
    templ_str += fr"""
            </div>
        </div> 
    </div> """
    
    return{
        'As1_u':As1_u,
        'As2':As2,
        'As_min':As_min,
        'As_max':As_max,
        'sigma_s1e':sigma_s1e,
        'alpha_u':alpha_u,
        'templ_str':templ_str
    }

def calcul_aciers_elu_compression_non_limite(b:Length, h:Length, cnom:Length, diametre_barre:Length, classe_beton:Concrete_Class, classe_acier: Steel_Class, classe_ciment:Cement_Class, RH:Literal["80%","50%"], ho:Length, t:int, MEd:Moment, Mser:Moment, type_ouvrage: Literal["P","B"], palier: Literal["I","H"], µ_lu=None):
    templ_str = """
        <div style="margin-left:90px;">
    """
    Es = 2e5
    Ec_eff = calcul_module_effectif_tangent(classe_beton, classe_ciment, RH, ho.to_m(), t)
    
    alpha_e = round(Es / Ec_eff,2)
    gamma = round(MEd.to_MNm() / Mser.to_MNm(),2)
    
    As2 = 0
    MTu = 0
    fck = calcul_resistance_caracteristique_compression(classe_beton, classe_ciment, t)
    fcm = calcul_resistance_moyenne_compression(fck,classe_ciment,t=28)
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
    fcu = round(neta * alpha_cc * fck / gamma_c, 2) 
    fctm = calcul_resistance_traction_28j(classe_beton)
    fyk, ductilite = extract_steel_info(classe_acier)  
    fyd = round(fyk / gamma_s,2)
    d = round(h.to_m() - cnom.to_m(),2)
    d_prime = round(cnom.to_m() + diametre_barre.to_m()/2,2)
    delta_prime = round(d_prime / d,2)
    sigma_s1e = None
    # Préparer toutes les expressions contenant des \ en dehors des {}
    sign_fck_50 = r"<" if fck < 50 else r"\geq"
    fctm_formula = r"0.3 \times \left[f_{{ck}} \right]^{{2/3}}" if fck <= 50 else r"2.12 \log\left(1 + \frac{f_{{cm}}}{10} \right)"
    fctm_expr = fr"0.3 \times \left[{fck} \right]^{{2/3}}" if fck <= 50 else fr"2.12 \log\left(1 + \frac{{{fcm}}}{10} \right)"
    sign_ctm = r"\leq" if fck <= 50 else r">"

    templ_str += fr"""
        <div id="caracteristiques_materiaux" style="margin-bottom:70px;">
            <h2 style="color:gray; font-size:20px;">1. Caractéristiques des matériaux</h2>
            <div>
                <h2 style="font-size:20px;">1.1. Béton</h2>
                <p>
                    <b>La résistance caractéristique à la compression du béton : </b>
                    <p>$ f_{{ck}} = {fck} MPa {sign_fck_50}\ 50\,\text{{MPa}} \Rightarrow \begin{{cases}}
                        \lambda & \text{{= {lamda}}} \\
                        \eta & \text{{= {neta}}} \\
                    \end{{cases}} $<br></p>
                    
                    <b style="margin-top:30px;">La contrainte uniforme de compression du béton : </b>
                    <p>$ f_{{cu}} = \eta \cdot \alpha_{{cc}} \cdot \dfrac{{f_{{ck}}}}{{\gamma_c}} \Rightarrow f_{{cu}} = {neta} \cdot {alpha_cc} \cdot \dfrac{{{fck}}}{{{gamma_c}}} = {fcu}\ \text{{MPa}} $<br></p>

                    <b style="margin-top:30px;">La resistance à la traction du béton à 28 jours : </b>
                    <p>$ f_{{ck}} {sign_ctm} 50\,\text{{MPa}} \Rightarrow f_{{ctm}} = {fctm_formula} = {fctm_expr} = {fctm}\ \text{{MPa}} $<br></p>

                    <b style="margin-top:30px;">La contrainte limite de compression du béton à l’ELS : </b>
                    <p>$ \bar{{\sigma_c}} = k_3 \cdot f_{{ck}} \Rightarrow \bar{{\sigma_c}} = 0.6 \cdot {fck} = {round(0.6 * fck, 2)}\ \text{{MPa}} $</p>
                
                    <b style="margin-top:30px;">La module effectif tangent du béton : </b>
                    <p>$ E_{{c,eff}} = \dfrac{{E_{{cm}}(t_0)}}{{1 + \varphi\left( \infty , t_0 \right) }} \Rightarrow E_{{c,eff}} = {Ec_eff}MPa  $<br></p>
                </p>

                <h2 style="font-size:20px;">1.2. Aciers</h2>
                <p>
                    <b style="margin-top:30px;">La limite d'élasticité des aciers $ f_{{yd}}$: </b>
                    <p>$ f_{{yd}} = \dfrac{{f_{{yk}}}}{{\gamma_s}} \Rightarrow f_{{yd}} = \dfrac{{{fyk}}}{{{gamma_s}}} = {fyd}\ \text{{MPa}} $<br></p>
                    
                    <b style="margin-top:30px;">La contrainte limite de traction de l'acier à l’ELS : </b>
                    <p>$ \bar{{\sigma_s}} = k_3 \cdot f_{{yk}} \Rightarrow \bar{{\sigma_s}} = 0.8 \cdot {fyk} = {round(0.8 * fyk, 2)}\ \text{{MPa}} $</p>
                </p>
                
                <p style="margin-top:30px;">
                    <b>Le coefficient d'équivanlence $\alpha_e$ :</b>
                    <p>$\alpha_e = \dfrac{{E_s}}{{E_{{c,eff}} }} = \dfrac{{{Es}}}{{{Ec_eff}}} = {alpha_e} $</p>
                </p>
            </div>
        </div>

        <div id="sollicitations_de_flexion" style="margin-bottom:70px;">
            <h2 style="color:gray; font-size:20px;">2. Sollicitations de flexion</h2>
            <ul style="list-style-type:disc;">
                <li>À l'état limite ultime (ELU) : $M_{{Ed}} = {MEd.to_kNm()}$ kN·m</li>
                <li>À l'état limite de service (ELS) : $M_{{ser}} = {Mser.to_kNm()}$ kN·m</li>
                <li>Coefficient $\gamma$ : $\gamma = \dfrac{{M_{{Ed}}}}{{M_{{ser}}}} = \dfrac{{{MEd.to_kNm()}}}{{{Mser.to_kNm()}}} = {gamma}$</li>
            </ul>
        </div>
    """
    templ_str += fr"""
        <div id="calcul-armatures">
            <h2 style="color:gray; font-size:20px;">3.Calcul des armatures à l'ELU dans le cas où la compression du béton n'est pas limitée</h2>
    """
    
    µ_cu = round(MEd.to_MNm() / (b.to_m() * d**2 * fcu),4)
    templ_str += fr"""
        <b>Moment ultime réduit $\mu_{{cu}}$ : </b>
        <p>$ \mu_{{cu}} = \dfrac{{M_{{Ed}}}}{{b_w . d^2 . f_{{cu}} }} \Rightarrow $    $\mu_{{cu}} =  \dfrac{{{MEd.to_MNm()}}}{{{b.to_m()} \times {d}^2 \times {fcu}}} = {µ_cu} $</p>
    """
    
    if µ_lu == None:
        if classe_beton == "C55/67":
            if fyk == 400 : µ_lu = 0.3772
            elif fyk == 500 : µ_lu = 0.3558
        elif classe_beton == "C60/75":
            if fyk == 400 : µ_lu = 0.3671
            elif fyk == 500 : µ_lu = 0.3449
        elif classe_beton == "C70/85":
            if fyk == 400 : µ_lu = 0.3521
            elif fyk == 500 : µ_lu = 0.3292
        elif classe_beton == "C80/95":
            if fyk == 400 : µ_lu = 0.3401
            elif fyk == 500 : µ_lu = 0.3169
        elif classe_beton == "C90/105":
            if fyk == 400 : µ_lu = 0.3315
            elif fyk == 500 : µ_lu = 0.3086
        else:
            if fyk == 400 : µ_lu = 0.3916
            elif fyk == 500 : µ_lu = 0.3717
        templ_str += fr"""
            <p style="font-weight:bold; margin-top:40px;">Moment limite ultime réduit $\mu_{{lu}}$ : </p>
            <p>Pour un béton de classe {classe_beton} et pour des aciers {classe_acier}, $\mu_{{lu}} = {µ_lu} $</p>
        """
    
    if µ_cu <= µ_lu:
        As2 = 0
        sigma_s1e = 1
        templ_str += fr"""
            <p>$\mu_{{cu}} = {µ_cu} \leq \mu_{{lu}} = {µ_lu} \Rightarrow \text{{Pas besoin d\'armatures comprimés, donc}} A_{{s2}} = 0, \sigma_{{s1,e}} = 1 $</p>
        """
    else:
        Mlu = round(µ_lu * b.to_m() * fcu * d**2,3)
        alpha_1 = round((1 - math.sqrt(1 - 2 * µ_lu)) * 1/lamda, 4)
        εc = round(calcul_ε_cu(fck),4)
        εs2u = round(εc * (alpha_1 - delta_prime)/alpha_1,4)
        ε_yd = round(fyd/Es,4)
        templ_str += fr"""
            <p style="font-weight:bold; margin-top:35px;">$\mu_{{cu}} = {µ_cu} > \mu_{{lu}} = {µ_lu}$ </p>
            <p style="font-weight:bold; margin-top:20px;">Moment limite ultime $M_{{lu}}$ : </p>
            <p>$M_{{lu}} = \mu_{{lu}} \cdot b_w \cdot f_{{cu}} \cdot d^2 \Rightarrow  M_{{lu}} = {µ_lu} \times {b.to_m()} \times {fcu} \times {d}^2 = {Mlu} MN.m $</p>
            <p>Pour $f_{{ck}} = {fck} MPa  $ , on a : $ \Rightarrow \varepsilon_{{c}} = \varepsilon_{{cu2}} = \varepsilon_{{cu3}} ={εc}  $</p>
            <p>Le raccourcissement ultime des aciers comprimés $\varepsilon_{{s2u}} = \varepsilon_{{c}} \dfrac{{\alpha_1 - \delta^{{,}} }}{{\alpha_1 }} \Rightarrow \varepsilon_{{s1}} = {εc} \times \dfrac{{{alpha_1} - {delta_prime}}}{{{alpha_1} }} = {εs2u} $</p>
            <p style="margin-top:40px;">Soit $\varepsilon_{{yd}} $ <b>l'allongement des aciers tendus</b> lorsque $\sigma_s = f_{{yd}} $ </p>
            <p>$\varepsilon_{{yd}} = \dfrac{{f_{{yd}} }}{{E_s}} \Rightarrow \varepsilon_{{yd}} = \dfrac{{{fyd}}}{{2.10^5}} = {ε_yd} $</p>
        """   
    
        if ε_yd <= εs2u:
            expr_palier = "incliné" if palier == "I" else "horizontal"
            templ_str += fr"""
                <p style="margin-top:40px;">On a $\varepsilon_{{yd}} = {ε_yd} \leq \varepsilon_{{s2,u}} = {εs2u} $. Donc nous allons dimensionner en utilsant le diagramme de palier {expr_palier} </p>
            """
            A_, B_ = calcul_A_B_(alpha_e, palier)
            A_, B_ = round(A_,3), round(B_,3)
            if palier == "I":
                templ_str += fr"""
                    <p>$A = 13 - \dfrac{{5}}{{\alpha_e}}, B = -9 + \dfrac{{6855}}{{\alpha_e}} \Rightarrow A = 13 - \dfrac{{5}}{{{alpha_e}}} = {A_}, B = -9 + \dfrac{{6855}}{{{alpha_e}}} = {B_}  $</p>
                """
            else:
                templ_str += fr"""
                    <p>$A = 13 + \dfrac{{0.5}}{{\alpha_e}}, B = 1 + \dfrac{{6517}}{{\alpha_e}} \Rightarrow A = 13 + \dfrac{{0.5}}{{{alpha_e}}} = {A_}, B = 1 + \dfrac{{6517}}{{{alpha_e}}} = {B_}  $</p>
                """
            sigma_s2u = round(0.6 * alpha_e * gamma * fck - delta_prime * (A_ * fck + B_),2)
            templ_str += fr"""
                <p style="font-weight:bold; margin-top:40px;">Contrainte ultime des aciers comprimés à l'ELU $\sigma_{{s2,u}}$ : </p>
                <p>$
                \begin{{aligned}}
                    \sigma_{{s2,u}} & = -\delta^{{'}} \left( A \cdot f_{{ck}} + B \right) + 0.6 . \alpha_e . \gamma . f_{{ck}}  \\ \
                            & = {delta_prime} \left( {A_} \times {fck} + {B_} \right) + 0.6 \times {alpha_e} \times {gamma} \times {fck}  \\ \
                    \sigma_{{s2,u}} & = {sigma_s2u} MPa 
                \end{{aligned}} 
                $</p>
            """
        else: 
            sigma_s2u = round(Es * εs2u,2)
            templ_str += fr"""
                <p style="margin-top:40px;">On a $\varepsilon_{{yd}} = {ε_yd} > \varepsilon_{{s2,u}} = {εs2u} $. Donc la contrainte ultime des aciers comprimés à l'ELU : </p>
                <p>$\sigma_{{s2,u}} = E_s \cdot \varepsilon_{{s2,u}} \Rightarrow sigma_{{s2,u}} = 2.10^5 \times {εs2u} = {sigma_s2u} MPa $</p>
            """
        sigma_s2e = sigma_s2u
        templ_str += fr"""
            <p>$\sigma_{{s2,e}} = sigma_{{s2,u}} = {sigma_s2u} MPa $</p>
        """
        As2 = round((MEd.to_MNm() - Mlu)* 10**4/((d - d_prime)*sigma_s2e),2)
        templ_str += fr"""
            <p style="font-weight:bold; margin-top:40px;">La section théorique d'aciers comprimés vaut donc :  </p>
            <p>$ A_{{s2}} = \dfrac{{M_{{Ed}} - M_{{lu}} }}{{ \left(d - d^{{'}} \right) \cdot \sigma_{{s2,e}} }}  \Rightarrow $ <span style="padding:15px; border:2px solid black;">$ A_{{s2}} = \dfrac{{{MEd.to_MNm()} - {Mlu} }}{{ \left({d} - {d_prime} \right) \times 10^{{-4}} \times {sigma_s2e} }} = {As2} cm^2 $</span></p> 
            <p>On a donc : $ \Rightarrow \mu_{{cu}} = \mu_{{lu}} = {µ_lu}, M_{{Ed}} = M_{{lu}} = {Mlu} MN.m  $</p>
        """
        µ_cu = µ_lu
        MEd = Moment(Mlu,'MN.m')
    
    alpha_u = round((1 - math.sqrt(1 - 2 * µ_cu)) * 1/lamda, 2)
    templ_str += fr"""
        <p style="font-weight:bold; margin-top:40px;">Hauteur relative de l'axe neutre à l'ELU  : </p>
        <p>$\Rightarrow \alpha_u = \dfrac{{1}}{{\lambda}} \left[ 1 - \sqrt{{1 - 2 \cdot \mu_{{cu}}}} \right] \Rightarrow  $ $\alpha_u = \dfrac{{1}}{{{lamda}}} \left[ 1 - \sqrt{{1 - 2 \times {µ_cu}}} \right] = {alpha_u} $</p>
    """
    
    if µ_cu <= 0.225 :
        zc = round(d * (1 - 0.6*µ_cu),3)
        templ_str += fr"""
            <p style="margin-top:40px;">On a $\mu_{{cu}} = {µ_cu} \leq 0.225 $.D'où le bras de levier de la resultante des contraintes de compression du béton par rapport aux aciers tendus à l'ELU est exprimée par :</p>
            <p>$z_c = d\left( 1 - 0.6.\mu_{{cu}} \right)  \Rightarrow z_c = {d} \left( 1 - 0.6 \times {µ_cu} \right) = {zc} m $</p>
        """
    else:
        zc = round(d * (1 - lamda*alpha_u/2),3)
        templ_str += fr"""
            <p style="margin-top:40px;">On a $\mu_{{cu}} = {µ_cu} > 0.225 $. D'où le bras de levier de la resultante des contraintes de compression du béton par rapport aux aciers tendus à l'ELU est exprimée par :</p>
            <p>$z_c = d\left( 1 - \dfrac{{\lambda}}{{2}}\alpha_{{u}} \right)  \Rightarrow z_c = {d} \left( 1 - \dfrac{{{lamda}}}{{2}}{alpha_u} \right) = {zc} m $</p>
        """
      
    
    if As2 :
        As1_u = round(MEd.to_MNm() * 10**4/(zc * fyd)  + As2 * (sigma_s2e / fyd),2)
        templ_str += fr"""
            <p style="font-weight:bold; margin-top:40px;">La section d'aciers en zone tendue est donné par :</p>
            <p>$A_{{s1,u}} = \dfrac{{M_{{Ed}}}}{{z_c . f_{{yd}} }} + A_{{s2}}\dfrac{{\sigma_{{s2,e}}}}{{f_{{yd}}}}   \Rightarrow $ <span style="padding:15px; border:2px solid black;">$ A_{{s1,u}} = \dfrac{{{MEd.to_MNm()}}}{{{zc} \times {fyd} }} 10^4 + {As2}\dfrac{{{sigma_s2e}}}{{{fyd}}} = {As1_u} cm^2  $</span></p>
        """
    else:
        As1_u = round(MEd.to_MNm() * 10**4/(zc * fyd) ,2)
        templ_str += fr"""
            <p style="font-weight:bold; margin-top:40px;">La section d'aciers en zone tendue est donné par :</p>
            <p>$A_{{s1,u}} = \dfrac{{M_Ed}}{{z_c . f_{{yd}} }}   \Rightarrow $ <span style="padding:15px; border:2px solid black;">$ A_{{s1,u}} = \dfrac{{{MEd.to_MNm()}}}{{{zc} \times {fyd} }} 10^4 = {As1_u} cm^2  $</span></p>
        """
    
    d = Length(d)
    fct_eff = round(max(fctm * (1.6 - h.to_mm()/1000), fctm),2)
    As_min = round(max(0.26  * fct_eff/fyk * b.to_cm() * d.to_cm(), 0.0013 * b.to_cm() * d.to_cm()),2)
    As_max = round(0.04 * b.to_cm() * d.to_cm(),2)
    templ_str += fr"""
        <p style="margin-top:40px;">Soit $f_{{ct,eff}}$ la resistance effective à la traction, et $f_{{ctm,fl}}$ la résistance de fluage à la traction :</p>
        <p>$f_{{ct,eff}} = Max\begin{{cases}}
                        \left(1.6 - \dfrac{{h}}{{1000}} \right) f_{{ctm}} & = \left(1.6 - \dfrac{{{h.to_mm()}}}{{1000}} \right) {fctm} = {round(fctm * (1.6 - h.to_mm()/1000),2)} MPa  \\
                        f_{{ctm}} & = {fctm} MPa
                    \end{{cases}} 
            = {fct_eff} MPa
        $</p>
        <p style="font-weight:bold; margin-top:20px;">La section d'acier minimale est donnée par :</p>
        <p>$A_{{s,min}}  = Max\begin{{cases}}
                        0.26 \dfrac{{ f_{{ct,eff}} }}{{f_{{yk}} }} b_t . d & = 0.26 \dfrac{{{fct_eff}}}{{{fyk}}} \times {b.to_cm()} \times {d.to_cm()} = {round(0.26  * fct_eff/fyk * b.to_cm() * d.to_cm(),2)} cm^2  \\
                        0.0013 . b_t. d & = 0.0013 \times {b.to_cm()} \times {d.to_cm()} = {round(0.0013 * b.to_cm() * d.to_cm(),2)} cm^2
                    \end{{cases}} 
            = {As_min} cm^2
        $</p>
    """
    if As1_u < As_min :
        templ_str += fr"""
            <p style="margin-top:40px;">On a $ A_{{s1,u}} = {As1_u} cm^2 < A_{{s,min}} = {As1_u} cm^2 $, donc on va prendre :  <span style="padding:15px; border:2px solid black;">$A_{{s1,u}} = A_{{s,min}} = {As_min} cm^2 $</span></p>
        """
    else:
        templ_str += fr"""
            <p style="margin-top:40px;">On a $ A_{{s1,u}} = {As1_u} cm^2 \geq A_{{s,min}} = {As_min} cm^2 $ <b>(OK)</b></p>
        """
    templ_str += fr"""
        <p style="font-weight:bold; margin-top:20px;">La section d'acier maximale est donnée par :</p>
        <p>$A_{{s,max}} = 0.04 . A_c = 0.04 \times {round(b.to_cm() * h.to_cm(),2)} = {As_max}cm^2 $</p> 
    """
    if As1_u + As2 > As_max :
        templ_str += fr"""
            <p style="margin-top:40px;">On a $ A_{{s1,u}} + A_{{s2}}  = {round(As1_u + As2,2)} cm^2 > A_{{s,max}} = {As_max} cm^2 \Rightarrow $ <b>il faudra augmenter la section du coffrage</b></p>
        """
    else:
        templ_str += fr"""
            <p style="margin-top:40px;">On a $ A_{{s1,u}} + A_{{s2}}  = {round(As1_u + As2,2)} cm^2 \leq A_{{s,max}} = {As_max} cm^2 \Rightarrow $ <b>OK</b></p>
        """
    templ_str += fr"""
            </div>
        </div> 
    </div> """
    
    return{
        'As1_u':As1_u,
        'As2':As2,
        'As_min':As_min,
        'As_max':As_max,
        'sigma_s1e':sigma_s1e if sigma_s1e else fyd,
        'alpha_u':alpha_u,
        'templ_str':templ_str
    }

def calcul_aciers_elu_compression_limite(b:Length, h:Length, cnom:Length, diametre_barre:Length, classe_beton:Concrete_Class, classe_acier: Steel_Class, classe_ciment:Cement_Class, RH:Literal["80%","50%"], ho:Length, t:int, MEd:Moment, Mser:Moment, type_ouvrage: Literal["P","B"], palier: Literal["I","H"], µ_lu=None):
    if palier == "H":
        return calcul_aciers_elu_palier_horizontal(b, h, cnom, diametre_barre, classe_beton, classe_acier, classe_ciment, RH, ho, t, MEd, Mser, type_ouvrage, µ_lu)
    else:
        return calcul_aciers_elu_palier_incline(b, h, cnom, diametre_barre, classe_beton, classe_acier, classe_ciment, RH, ho, t, MEd, Mser, type_ouvrage, µ_lu)

def calcul_aciers_elu_section_rectangulaire(classe_exposition:str, b:Length, h:Length, cnom:Length, diametre_barre:Length, classe_beton:Concrete_Class, classe_acier: Steel_Class, classe_ciment:Cement_Class, ho:Length, t:int, MEd:Moment, Mser:Moment, type_ouvrage: Literal["P","B"], palier: Literal["I","H"], µ_lu=None):
    """Cette fonction permet de calculer les aciers d'une section rectangulaire à l'ELU selon sa classe d'exposition, l'ensemble de structure (Pont ou bâtiment)

    Args:
        classe_exposition (str): Classe d'exposition de l'élement
        b (Length): largeur de la section
        h (Length): hauteur de la section
        cnom (Length): enrobage
        diametre_barre (Length): plus grand diamètre de barre
        classe_beton (Concrete_Class): la classe de beton (par exemple C20/25, C25/30, etc...)
        classe_acier (Steel_Class): la classe de l'acier (par exemple S500A, S400A, etc..)
        classe_ciment (Cement_Class): la classe de ciment (par exemple 42.5R, 53.5N, etc..)
        ho (Length): est le rayon moyen de l'élement à dimensionner
        t (int): nombre de jours pour la resistance de compression du béton
        MEd (Moment): Moment à l'ELU de l'élément à ferrailler
        Mser (Moment): Moment à l'ELS de l'élément à ferrailler
        type_ouvrage (Literal["P","B"]): C'est l'ouvrage structurel auquel fait partie notre élément ("P" pour pont et "B" pour bâtiment)
        palier (Literal["I","H"]): C'est le type de diagramme de palier pour les aciers (Cela concerne uniquement les XD, XF, XS), "I" pour palier incliné, "H" pour palier horizontal

    Returns:
        _type_: _description_
    """
    RH = calcul_humidite_relative(classe_exposition)
    if "D" in classe_exposition or "F" in classe_exposition or "S" in classe_exposition :
        return calcul_aciers_elu_compression_limite(b, h, cnom, diametre_barre, classe_beton, classe_acier, classe_ciment, RH, ho, t, MEd, Mser, type_ouvrage, palier, µ_lu)
    else:
        return calcul_aciers_elu_compression_non_limite(b, h, cnom, diametre_barre, classe_beton, classe_acier, classe_ciment, RH, ho, t, MEd, Mser, type_ouvrage, palier, µ_lu)
    


def calcul_mu_ab(fck,ductilite):
    if fck <=50 :
        if ductilite=="A":
            mu_ab=0.1019
        elif ductilite=="B":
            mu_ab= 0.0561
        elif ductilite=="C":
            mu_ab= 0.0387
        else:
           print("Données non conformes")
    elif 50<=fck<=55:
        if ductilite=="A":
            mu_ab=0.0908
        elif ductilite=="B":
            mu_ab= 0.0494
        elif ductilite=="C":
            mu_ab= 0.0340
        else:
           print("Données non conformes") 
    elif 55<=fck<=60:
        if ductilite=="A":
            mu_ab=0.0846
        elif ductilite=="B":
            mu_ab= 0.0456
        elif ductilite=="C":
            mu_ab= 0.0314
        else:
           print("Classe de ductilité  non conforme") 
    elif 60<=fck<=70:
        if ductilite=="A":
            mu_ab=0.0771
        elif ductilite=="B":
            mu_ab= 0.0415
        elif ductilite=="C":
            mu_ab= 0.0285
        else:
           print("Classe de ductilité  non conforme")  
    elif 70<=fck<=80:
        if ductilite=="A":
            mu_ab=0.0723
        elif ductilite=="B":
            mu_ab= 0.0388
        elif ductilite=="C":
            mu_ab= 0.0265
        else:
           print("Classe de ductilité  non conforme")   
    elif 80<=fck<=90:
        if ductilite=="A":
            mu_ab=0.0699
        elif ductilite=="B":
            mu_ab= 0.0375
        elif ductilite=="C":
            mu_ab= 0.0256
        else:
           print("Classe de ductilité  non conforme")
    else:
        print("Entrez une classe de resistance convenable")        
    return mu_ab    

def calcul_mu_lu(fck,fyk,gamma):
    alpha_e=15
    if fyk==500:
        A = 75.3*fck - 189.8
        B = -5.6*fck + 874.5
        C = 0.03*fck - 12.5
        K = (A + B*alpha_e+C*(alpha_e)**2)/1e4
        mu_lu=(fck*K)/((4.62-1.66*gamma)*fck+(165.69-79.62*gamma))
    else:
        A = 71.2*fck + 108
        B = -5.2*fck + 847.4
        C = 0.04*fck - 13
        K = (A + B*alpha_e+C*(alpha_e)**2)/1e4
        mu_lu=(fck*K)/((4.69-1.70*gamma)*fck+(159.9-76.2*gamma))
        

    return mu_lu

def calcul_acier_poutre_rectangulaire(h,b,Melu,Mels,fck,fyk,C,phi,ductilite):
    
    """Cette fonction calcule et renvoi la section d'acier nécessaire pour assurer
    la resistance d'une poutre en flexion
    Args:
        b(réel): Largeur de la poutre (cm)
        h(réel): Hauteur totale de la poutre (cm)
        Melu(réel): Moment à l'état limite ultime (KN.m)
        Mels(réel): Moment à l'état limite de service(KN.m)
        fck(réel): Résistance caractéristique du béton (MPa)
        fyk(réel): Résistance caractéristique de l'acier (MPa)
        ductilite(réel): Classe de ductilité: 'A', 'B', ou 'C'
        C(réel): Enrobage (mm)
        phi(réel): Diamètre moyen des armatures (mm)  
    
    """
    Es=200000    #Module d'young de l'acier en Mpa
    gamma=Melu/Mels
    gamma_C=1.5                       #Coéfficient de sécurité du béton
    gamma_S=1.                        #Coéfficient de sécurité de l'acier
    alpha_e=15
    if fck<=50:
        lamda=0.8
        neta=1
    else:
        lamda=0.8-(fck-50)/400
        neta=1-(fck-50)/200
    alpha_cc=1
    fcd=(alpha_cc*fck)/gamma_C
    fyd=fyk/gamma_S
    epsilon_yd=fyd/Es
    fcu=neta*fcd
   #Résistance à la traction en fonction de la classe de béton
  
    if fck<=50:
        fctm=0.3*(fck)**(2/3)
    else:
        fcm=fck+8
        fctm=2.2*math.log(1+fcm/10)
    
    if 12<=fck<=50:
        epsilon_c2=2
    elif fck==55:
        epsilon_c2=2.2
    elif fck==60:
        epsilon_c2=2.3
    elif fck==70:
        epsilon_c2=2.4
    elif fck==80:
        epsilon_c2=2.5
    else:
        epsilon_c2=2.6
        
    if 12<=fck<=50:
        epsilon_cu2=3.5/1000
    elif fck==55:
        epsilon_cu2=3.1/1000
    elif fck==60:
        epsilon_cu2=2.9/1000
    elif fck==70:
        epsilon_cu2=2.7/1000
    elif fck==80:
        epsilon_cu2=2.6/1000
    else:
        epsilon_cu2=2.6/1000
    
    epsilon_cu3=epsilon_cu2        
   
    #Calcul
    Ccm=C/10
    Phicm=phi/10     #Conversion mm->cm
    d=h-(Ccm+Phicm/2)
    d_pr=Ccm+Phicm/2
    mu_ab=calcul_mu_ab(fck,ductilite)     #Moment ultime frontière
    mu_lu=calcul_mu_lu(fck,fyk,gamma) 
    mu_cu=1000*(Melu)/(b*(d**2)*fcu)  #1000 permet de convertir
    
    #Nécessité des aciers en zone comprimée
    delta=d_pr/d
    sigma_s2e=0
    if mu_cu<=mu_lu:
        As2=0
        sigma_s1e=0
    else:
        Mlu=(mu_lu*b*(d**2)*fcu)/1e3   #La division par 1000 permet d'obtenir le resultat en KN.m
        delta=d_pr/d
        if fyk==500:
            A =(-5/alpha_e)+13
            B=(6855/alpha_e)-9
        else:
            A=(0.5/alpha_e)+13
            B=(6517/alpha_e)+1
        sigma_s2e=0.6*alpha_e*gamma*fck-delta*(A*fck+B)      #Contrainte équivalente des acier comprimés
        sigma_s1e=(A*fck+B)-0.6*alpha_e*gamma*fck
        As2=(1000*(Melu-Mlu))/((d-d_pr)*sigma_s2e)             #La mutiplication par 1000 permet le conversion et le resultat est obtenu en Cm²
        mu_cu=mu_lu
        Melu=Mlu
    alpha_u=(1/lamda)*(1-math.sqrt(1-2*mu_cu)) 
    
    
    #Nature du pivot et calcul de epsilon_s1  
    if mu_cu<=mu_ab:
        Nature_pivot="A" 
        if ductilite =="A":
            epsilon_s1=22.5/1000
        elif ductilite=="B":
            epsilon_s1=45/1000
        else:
            epsilon_s1=67.5/1000
    else:
        Nature_pivot="B"  
        epsilon_c=epsilon_cu2
        epsilon_s1=epsilon_c*((1-alpha_u)/alpha_u)     
    
    #Calcul de la contrainte sigma_s1
    if epsilon_s1<=epsilon_yd:
        sigma_s1=Es*epsilon_s1
    else:
        if ductilite=="A":
            sigma_s1=432.71+952.38*epsilon_s1 
        elif  ductilite=="B":
            sigma_s1=433.20+727.27*epsilon_s1  
        else:
            sigma_s1=432.84+895.52*epsilon_s1 
    
    #Bras de levier
    Zc= d*(1-(lamda*alpha_u)/2)  
    
    #   Acier tentus
    if mu_cu>mu_lu:
       As1_u= (1000*Mlu)/(Zc*sigma_s1)+(As2*sigma_s2e)/sigma_s1e  #La mutiplication par 1000 permet le conversion et le resultat est obtenu en Cm²
    else:
        As1_u= (1000*Melu)/(Zc*sigma_s1)
        
    As_min=max(0.26*b*d*fctm/fyk,0.0013*b*d) 
    
    return{
        'As2':round(As2,2),
        'As1_u':round(As1_u,2),
        'As_min':round(As_min,2),
        'mu_ab':round(mu_ab,4),
        'mu_lu':round(mu_lu,4),
        'mu_cu':round(mu_cu,4),
        'sigma_s1e':round(sigma_s1e,2),
        'sigma_s2e':round(sigma_s2e,2),
        'delta':round(delta,2),
        'alpha_u':round(alpha_u,3),
        'Nature du pivot':Nature_pivot ,
        'epsilon_s1':round(epsilon_s1,3),
        'sigma_s1':round(sigma_s1,2)     
} 