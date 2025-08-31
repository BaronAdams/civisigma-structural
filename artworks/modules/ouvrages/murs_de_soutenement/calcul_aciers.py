import sys
from pathlib import Path
current_dir = Path(__file__).parent
import math
from sympy import symbols,Piecewise,integrate,Poly,diff,Eq,solve
sys.path.append(str(current_dir.parent))
from artworks.modules.ouvrages.murs_de_soutenement.Verification_els import Calcul_contraintes_ElLS_PR
sys.path.append(str(current_dir.parent.parent))
from artworks.modules.normes.eurocodes.EC2.flexion import calcul_acier_poutre_rectangulaire

def Calcul_acier_voile_t_p_L(Hv,Eo,Er,Es,He,beta,gamma_sol,phi_prime,fck,fyk,C,phi, p1,q1,p2,q2,dph,ductilite,MF=1):
    """Cette fonction calcule et renvois les sections d'acier dans les sections S1,S4,S5,S5,S6 d'un mur en T ou 
    d'un mur poids et dans les sections S1L,S3L,S4L,S5L
    
    Args:
        Ht(réel):Hauteur du mur(m)
        He(réel):Hauteur de la nappe d'eau(m)
        Eo(réel):Epaisseur sup du voile(m).
        Er(réel):Epaisseur inf du voile(m) 
        Es(réel):Epaisseur de la semelle(m)   
        He(réel):Hauteur de la nappe d'eau(m)
        fck(réel):Résistance caractéristique du béton (MPa)
        fyk(réel):Résistance caractéristique de l'acier (MPa)
        ductility_class(caractère): Classe de ductilité: 'A', 'B', ou 'C'
        C(réel): Enrobage (mm)
        phi_prime(réel): Diamètre moyen des armatures (mm)
        gamma_sol(réel):poids volumique du sol de remblai(KN/m3)
        gamma_sol_dej(réel):poids volumique déjaugé du sol de remblai(KN/m3)
        q1(réel):Surchage d'exploitation en amont du mur(KN/m²)
        q2(réel):Surchage d'exploitation éventuele à une distance dph du mur(KN/m²)
        p1(réel):Surchage permanente en amont du mur(KN/m²)
        p2(réel):Surchage permanente éventuele à une distance dph du mur(KN/m²)
        """
    
    gamma_b=25
    gamma_eau=10
    beta_rad=math.radians(beta)
    b=Er-Eo
    lamda_rad=math.atan((Er-Eo)/Hv)
    h1= Hv
    h4=(2*Hv/3)
    h5=Hv/2
    h6=Hv/3
    e1=Eo+b
    e4=Eo+(2*b)/3
    e5=Eo+(b/2)
    e6=Eo+(b/3)
    delta = 2/3 * phi_prime
    beta_rad = math.radians(beta)
    delta_rad = math.radians(delta)
    phi_prime_rad = math.radians(phi_prime)
    na=math.sin(phi_prime_rad+delta_rad)*math.sin(phi_prime_rad-beta_rad)
    da=math.cos(delta_rad+lamda_rad)*math.cos(beta_rad-lamda_rad)
    np=math.sin(phi_prime_rad+delta_rad)*math.sin(phi_prime_rad+beta_rad)
    dp=math.cos(delta_rad-lamda_rad)*math.cos(beta_rad-lamda_rad)
    Ka=((math.cos(phi_prime_rad-lamda_rad))**2)/(((math.cos(lamda_rad))**2)*(math.cos(delta_rad+lamda_rad))*(1+math.sqrt(na/da))**2)
    Kp=((math.cos(phi_prime_rad+lamda_rad))**2)/(((math.cos(lamda_rad))**2)*(math.cos(delta_rad-lamda_rad))*(1+math.sqrt(np/dp))**2)
    Ka=abs(Ka)
       
       
       
                    #DANS LA SECTION S1
    #Moment induit par le poids propre du mur
    Wpp_1=(Eo+e1)*(h1/2)*gamma_b 
    Mpp_1=(h1/2)*Wpp_1
    #Moment du à la poussée des terres
    Wsol_1=(1/2)*Ka*gamma_sol*(h1)**2
    Msol_1=Wsol_1*(h1/3)
    #Moment du à la poussée hydraulique 
    if He == None:
        He = 0
    Heau=He-Es
    b1=He+h1-Hv
    Weau_1=max(0,(1/2)*(gamma_eau)*(b1)**2)
    Meau_1=(b1/3)*Weau_1
    #Moment du aux surcharges amonts
    if dph*math.tan(phi_prime_rad)> Hv:
      
        Q=Ka*q1*h1
        P=Ka*p1*h1
    else :
        Q=Ka*(q1+q2)*h1
        P=Ka*(p1+p2)*h1
    MQ=Q*(h1/2)
    MP=P*(h1/2)
    
    #Combinaisons
    Melu_1=1.35*(Mpp_1+Msol_1+Meau_1+MP)+1.5*MQ     
    Mels_1=Mpp_1+Msol_1+Meau_1+MP+MQ    
      
        
        #DANS LA SECTION S4
    #Moment induit par le poids propre du mur
    Wpp_4=(Eo+e4)*(h4/2)*gamma_b 
    Mpp_4=(h4/2)*Wpp_4
    #Moment du à la poussée des terres
    Wsol_4=(1/2)*Ka*gamma_sol*(h4)**2
    Msol_4=Wsol_4*(h4/3)
    #Moment du à la poussée hydraulique 
    Heau=He-Es
    b4=He+h4-Hv
    Weau_4=max(0,(1/2)*(gamma_eau)*(b4)**2)
    Meau_4=(b4/3)*Weau_4
    #Moment du aux surcharges amonts
    if dph*math.tan(phi_prime_rad)> Hv:
      
        Q=Ka*q1*h4
        P=Ka*p1*h4
    else :
        Q=Ka*(q1+q2)*h4
        P=Ka*(p1+p2)*h4
    MQ=Q*(h4/2)
    MP=P*(h4/2)
    
    #Combinaisons
    Melu_4=1.35*(Mpp_4+Msol_4+Meau_4+MP)+1.5*MQ     
    Mels_4=Mpp_4+Msol_4+Meau_4+MP+MQ    
    
    
    
               #DANS LA SECTION S5
    #Moment induit par le poids propre du mur
    Wpp_5=(Eo+e5)*(h5/2)*gamma_b 
    Mpp_5=(h5/2)*Wpp_5
    #Moment du à la poussée des terres
    Wsol_5=(1/2)*Ka*gamma_sol*(h5)**2
    Msol_5=Wsol_5*(h5/3)
    #Moment du à la poussée hydraulique 
    Heau=He-Es
    b5=He+h5-Hv
    Weau_5=max(0,(1/2)*(gamma_eau)*(b5)**2)
    Meau_5=(b5/3)*Weau_5
    #Moment du aux surcharges amonts
    if dph*math.tan(phi_prime_rad)> Hv:
      
        Q=Ka*q1*h5
        P=Ka*p1*h5
    else :
        Q=Ka*(q1+q2)*h5
        P=Ka*(p1+p2)*h5
    MQ=Q*(h5/2)
    MP=P*(h5/2)
    
    #Combinaisons
    Melu_5=1.35*(Mpp_5+Msol_5+Meau_5+MP)+1.5*MQ     
    Mels_5=Mpp_5+Msol_5+Meau_5+MP+MQ  
    
    
           #DANS LA SECTION S6
    #Moment induit par le poids propre du mur
    Wpp_6=(Eo+e6)*(h6/2)*gamma_b 
    Mpp_6=(h6/2)*Wpp_6
    #Moment du à la poussée des terres
    Wsol_6=(6/2)*Ka*gamma_sol*(h6)**2
    Msol_6=Wsol_6*(h6/3)
    #Moment du à la poussée hydraulique 
    Heau=He-Es
    b6=He+h6-Hv
    Weau_6=max(0,(1/2)*(gamma_eau)*(b6)**2)
    Meau_6=(b6/3)*Weau_6
    #Moment du aux surcharges amonts
    if dph*math.tan(phi_prime_rad)> Hv:
      
        Q=Ka*q1*h6
        P=Ka*p1*h6
    else :
        Q=Ka*(q1+q2)*h6
        P=Ka*(p1+p2)*h6
    MQ=Q*(h6/2)
    MP=P*(h6/2)
    
    #Combinaisons
    Melu_6=1.35*(Mpp_6+Msol_6+Meau_6+MP)+1.5*MQ     
    Mels_6=Mpp_6+Msol_6+Meau_6+MP+MQ  
    
    #Conversion des épaisseurs en cm
    e1=100*e1
    e4=100*e4
    e5=100*e5 
    e6=100*e6
    b=100
    alpha_e=15
    sigma_c_adm=0.6*fck
    sigma_s_adm=0.8*fyk
    aciers1 = calcul_acier_poutre_rectangulaire(e1,b,Melu_1,Mels_1,fck,fyk,C,phi,ductilite)
    As2_1, As1_u_1, As_min_1 = aciers1['As2'], aciers1['As1_u'], aciers1['As_min']
    
    aciers4 = calcul_acier_poutre_rectangulaire(e4,b,Melu_4,Mels_4,fck,fyk,C,phi,ductilite)  
    As2_4, As1_u_4, As_min_4 = aciers4['As2'], aciers4['As1_u'], aciers4['As_min']
   
    aciers5 = calcul_acier_poutre_rectangulaire(e5,b,Melu_5,Mels_5,fck,fyk,C,phi,ductilite)  
    As2_5, As1_u_5, As_min_5 = aciers5['As2'], aciers5['As1_u'], aciers5['As_min']
    
    aciers6 = calcul_acier_poutre_rectangulaire(e6,b,Melu_6,Mels_6,fck,fyk,C,phi,ductilite)  
    As2_6, As1_u_6, As_min_6 = aciers6['As2'], aciers6['As1_u'], aciers6['As_min']
    
    cte1= Calcul_contraintes_ElLS_PR(As1_u_1,As2_1,Mels_1,b,e1,fck,fyk,C,phi_prime,alpha_e,MF)  
    sigma_c1,sigma_s1=cte1['sigma_c'] ,cte1['sigma_s']  
    
    cte4= Calcul_contraintes_ElLS_PR(As1_u_4,As2_4,Mels_4,b,e4,fck,fyk,C,phi_prime,alpha_e,MF)  
    sigma_c4,sigma_s4=cte4['sigma_c'] ,cte4['sigma_s']  
    
    cte5= Calcul_contraintes_ElLS_PR(As1_u_5,As2_5,Mels_5,b,e5,fck,fyk,C,phi_prime,alpha_e,MF)  
    sigma_c5,sigma_s5=cte5['sigma_c'] ,cte5['sigma_s']  
    
    cte6= Calcul_contraintes_ElLS_PR(As1_u_6,As2_6,Mels_6,b,e6,fck,fyk,C,phi_prime,alpha_e,MF)  
    sigma_c6,sigma_s6=cte6['sigma_c'] ,cte6['sigma_s']  
    
       
    return {
        'As2_1':round(As2_1,2),
        'As1_u_1':round(As1_u_1,2),# if As1_u_1 > As_min_1 else As_min_1, 
        'As_min_1':round(As_min_1,2), 
        'As2_4':round(As2_4,2),
        'As1_u_4':round(As1_u_4,2),# if As1_u_4 > As_min_4 else As_min_4, 
        'As_min_4':round(As_min_4,2), 
        'As2_5':round(As2_5,2),
        'As1_u_5':round(As1_u_5,2),# if As1_u_5 > As_min_5 else As_min_5, 
        'As_min_5':round(As_min_5,2), 
        'As2_6':round(As2_6,2),
        'As1_u_6':round(As1_u_6,2),# if As1_u_6 > As_min_6 else As_min_6, 
        'As_min_6':round(As_min_6,2), 
        'Melu_1':round(Melu_1),
        'Mels_1':round(Mels_1,2),
        'Melu_4':round(Melu_4,2),
        'Mels_4':round(Mels_4,2),
        'Melu_5':round(Melu_5,2),
        'Mels_5':round(Mels_5,2),
        'Melu_6':round(Melu_6,2),
        'Mels_6':round(Mels_6,2),
        'Ka':round(Ka,3),
        'e1':e1,
        'e4':e4,
        'e5':e5,
        'e6':e6,
        'sigma_c_adm':round(sigma_c_adm,2),
        'sigma_s_adm':round(sigma_s_adm,2),
        'sigma_c1':round(sigma_c1,2),
        'sigma_s1':round(sigma_s1,2),
        'sigma_c4':round(sigma_c4,2),
        'sigma_s4':round(sigma_s4,2),
        'sigma_c5':round(sigma_c5,2),
        'sigma_s5':round(sigma_s5,2),
        'sigma_c6':round(sigma_c6,2),
        'sigma_s6':round(sigma_s6,2),
    }


def Calcul_acier_patin(MA_u, MA_s, Vd_u, Vd_s, Es, Ls, Lp, gamma_sol, fck, fyk, C, phi, p, q, ductilite,MF=1):
    """Cette fonction calcule et renvoie la section
    d'acier à l'encastrement S2 du patin dans le voile 
    Cette fonction calcule et renvoi 
    Args:
        b(réel): Largeur de la poutre (cm)
        h(réel): Hauteur totale de la poutre (cm)
        MA_u(réel): Moment résultant à l'état limite ultime (KN.m)
        MA_s(réel):Moment résultant a l'état limite de service
        Mels(réel): Moment à l'état limite de service(KN.m)
        fck(réel): Résistance caractéristique du béton (MPa)
        fyk(réel): Résistance caractéristique de l'acier (MPa)
        ductilite(réel): Classe de ductilité: 'A', 'B', ou 'C'
        C(réel): Enrobage (mm)
        phi(réel): Diamètre moyen des armatures (mm)  
    
    """
    
    #La semelle repose directement sur le sol donc le sol porte directement son poids propre 
    #Cette partie d’ouvrage est uniquement soumise à la réaction du sol, le poids des terres 
    # aval au dessus du patin est négligeable et ces terres pourraient être enlevées. 
  
    eA_u = MA_u/Vd_u
    B_primeu = Ls-2*eA_u
    sigm_vd_u = Vd_u/(B_primeu*1)
    Melu_2 = (sigm_vd_u*Lp**2)/2
    print("sigma_vd_u = ",sigm_vd_u)
    print("Melu2 = ",Melu_2)
    
    eA_s = MA_s/Vd_s
    B_primes = Ls-2*eA_s
    sigm_vd_s = Vd_s/B_primes
    Mels_2 = (sigm_vd_s*Lp**2)/2
    print("Mels2 = ",Mels_2)
    
    alpha_e=15
    b = 100
    e2 = 100*Es
    aciers2 = calcul_acier_poutre_rectangulaire(e2, b, Melu_2, Mels_2, fck, fyk, C, phi, ductilite)
    As2_2, As1_u_2, As_min_2 = aciers2['As2'], aciers2['As1_u'], aciers2['As_min']
    cte2= Calcul_contraintes_ElLS_PR(As1_u_2,As2_2,Mels_2,b,e2,fck,fyk,C,phi,alpha_e,MF)  
    sigma_c2,sigma_s2=cte2['sigma_c'] ,cte2['sigma_s']  
    
    
    return{
        'As2_2':round(As2_2,2),
        'As1_u_2':round(As1_u_2/10,2), 
        'As_min_2':round(As_min_2,2),
        'e2': round(e2,2),
        'sigma_c2':round(sigma_c2,2),
        'sigma_s2':round(sigma_s2,2)
    }
    
# res = Calcul_acier_patin(MA_u= 367.62, MA_s=280.13, Vd_u=361.72, Vd_s=311.64, Es=0.25, Ls=2.80, Lp=0.65, gamma_sol=20, fck=25, fyk=500, C=40, phi=20, p=0, q=0, ductilite="B")
# print(res)
    
def Calcul_acier_talon(MA_u,MA_s,Ht,Hv,He,Vd_u,Vd_s,Es,Er,Eo,Ls,Lt,gamma_sol,fck,fyk,C,phi,beta,ductilite, p1,p2,q1,q2,dph,MF=1):
    """Cette fonction calcule et renvoie la section
    d'acier à l'encastrement S3 du talon dans le voile 
    Cette fonction calcule et renvoi 
    Args:
        b(réel): Largeur de la poutre (cm)
        h(réel): Hauteur totale de la poutre (cm)
        MA_u(réel): Moment résultant à l'état limite ultime (KN.m)
        MA_s(réel):Moment résultant a l'état limite de service
        Mels(réel): Moment à l'état limite de service(KN.m)
        fck(réel): Résistance caractéristique du béton (MPa)
        fyk(réel): Résistance caractéristique de l'acier (MPa)
        ductilite(réel): Classe de ductilité: 'A', 'B', ou 'C'
        C(réel): Enrobage (mm)
        phi(réel): Diamètre moyen des armatures (mm)  
    
    """
    
     #Cette partie d’ouvrage est  soumise à la réaction du sol et le poids du remblai du
    #dessus ainsi que les surcharges et éventuellement de l'eau
   
    eA_u = MA_u/Vd_u
    B_primeu= Ls - 2*eA_u
    sigma_vd_u = Vd_u/B_primeu
    beta_rad = math.radians(beta)
    lamda_rad = math.atan((Er-Eo)/Hv)
    gamma_b = 25
    gamma_eau= 10
    Hv = Ht - Es
    b = Er - Eo
    W7 = (Lt/2) * (Hv + b*math.tan(beta_rad) + Hv + (Lt+b)*math.tan(beta_rad)) * gamma_sol
    W8 = (Hv + b*math.tan(beta_rad)) * (b/2) * gamma_sol
    W_sol = (W7+W8)/Lt
    s = max(He-Es,0)
    x = s*math.tan(lamda_rad)
    Weau = (((Lt+Lt+x)*(s/2))*gamma_eau)/Lt
    #surchages
    if dph<Lt:
        WQ = (q1+q2)
        WP = p1+p2
    else:
        WQ = q1
        WP = p1
     
    alpha_e=15       
    sigma_t_u = 1.35*(W_sol + Weau + WP) + 1.5*WQ
    sigma_t_s = W_sol + Weau + WP + WQ
   
    Melu_3 = abs(sigma_t_u *(Lt**2)/2  -  sigma_vd_u*((max(0,2*eA_u-(Ls-Lt)))**2)/2)
    eA_s = MA_s/Vd_s
    B_primes = Ls-2*eA_s
    sigma_vd_s = Vd_s/B_primes
    Mels_3 = abs(sigma_t_s * (Lt**2)/2  -  sigma_vd_s*((max(0,2*eA_s-(Ls-Lt)))**2)/2)
    b = 100
    e3 = 100*Es
    aciers3 = calcul_acier_poutre_rectangulaire(e3, b, Melu_3, Mels_3, fck, fyk, C, phi,ductilite)
    As2_3, As1_u_3, As_min_3 = aciers3['As2'], aciers3['As1_u'], aciers3['As_min']
    # print("As1_u_3 = ",As1_u_3)
    # print("As2_3 = ",As2_3)
    # print("Mels_3 = ",Mels_3)
    # print("b, = ",b)
    # print("e3, = ",e3)
    # print("fck, = ",fck)
    # print("fyk, = ",fyk)
    # print("C, = ",C)
    # print("phi, = ",phi)
    # print("alpha_e = ",alpha_e)
    # print("MF = ",MF)
    cte3= Calcul_contraintes_ElLS_PR(As1_u_3,As2_3,Mels_3,b,e3,fck,fyk,C,phi,alpha_e,MF)  
    sigma_c3,sigma_s3=cte3['sigma_c'] ,cte3['sigma_s']  
    
    return{
        'As2_3':round(As2_3,3),
        'As1_u_3':round(As1_u_3,3), 
        'As_min_3':round(As_min_3,2),
        'e3':round(e3,2),
        'sigma_c3':round(sigma_c3,2),
        'sigma_s3':round(sigma_s3,2)
    }    

def Calcul_acier_voile_contrefort(Hv,He,l,Eo,Es,phi_prime,gamma_sol,beta,CDR,fck,fyk,C,phi, p1,q1,p2,q2,dph,ductilite,MF=1):#,travee):
    """Cette fonction calcule et renvoi les sections d'acier dans le rideau d'un mur de 
    soutennement ent T renforcé par des contreforts régulièrement espacés; Le rideau fonctionne 
    en dalle continue horizontale et prend appuis sur les contreforts. On considère alors les dalles d'un mètre 
    de hauteur(Largeur de calcul) à partir du bas.Le diagramme de charge 
    est admis rectangulaire avec sa valeur maximale en pieds de la tranche
    Args
        Ht(réel):Hauteur du mur(m)
        Hv(réel):Hauteur du voile(m)
        Eo(réel):Epaisseur sup du voile(m).
        Es(réel):Epaisseur de la semelle(m)   
        He(réel):Hauteur de la nappe d'eau(m)
        fck(réel):Résistance caractéristique du béton (MPa)
        fyk(réel):Résistance caractéristique de l'acier (MPa)
        ductility_class(caractère): Classe de ductilité: 'A', 'B', ou 'C'
        C(réel): Enrobage (mm)
        phi_prime(réel): Diamètre moyen des armatures (mm)
        gamma_sol(réel):poids volumique du sol de remblai(KN/m3)
        l(réel): distance entre deux contreforts
        travee(carractère):position de la travée étudiée(rive,intermédiare)  
        MF(carractère): Maitrise de la fissuration()
"""
#Nous repartissons le rideau en quatres zones et nous dimmentionnons la première tranche d'un mètre 
#de chaque zone à partir du bas 
    if CDR=="Coulé en place":
        delta=phi_prime
    else:
        delta=2*phi_prime/3
    gamma_b=25
    gamma_eau=10
    beta_rad= math.radians(beta)
    phi_prime_rad= math.radians(phi_prime)
    Er=Eo
    b=Er-Eo
    lamda_rad=math.atan((Er-Eo)/Hv)
    h1= Hv
    h4=2*Hv/3
    h5=Hv/2
    h6=Hv/3
    
    beta_rad = math.radians(beta)
    delta_rad = math.radians(delta)
    # phi_prime_rad = math.radians(phi)
    na=math.sin(phi_prime_rad+delta_rad)*math.sin(phi_prime_rad-beta_rad)
    da=math.cos(delta_rad+lamda_rad)*math.cos(beta_rad-lamda_rad)
    np=math.sin(phi_prime_rad+delta_rad)*math.sin(phi_prime_rad+beta_rad)
    dp=math.cos(delta_rad-lamda_rad)*math.cos(beta_rad-lamda_rad)
    Ka=((math.cos(phi_prime_rad-lamda_rad))**2)/(((math.cos(lamda_rad))**2)*(math.cos(delta_rad+lamda_rad))*(1+math.sqrt(na/da))**2)
    Kp=((math.cos(phi_prime_rad+lamda_rad))**2)/(((math.cos(lamda_rad))**2)*(math.cos(delta_rad-lamda_rad))*(1+math.sqrt(np/dp))**2)
    
    # Ka=((math.cos(phi_prime_rad-lamda_rad))**2)/(((math.cos(lamda_rad))**2)*(math.cos(delta_rad+lamda_rad))*(1+math.sqrt(na/da))**2)
    # Kp=((math.cos(phi_prime_rad+lamda_rad))**2)/(((math.cos(lamda_rad))**2)*(math.cos(delta_rad-lamda_rad))*(1+math.sqrt(np/dp))**2)
               #Zone 1 entre 0 et Hv/3
   #poussée induite par le poids propre du mur
    PWpp_1=Eo*1*gamma_b 
    PWsol_1=Ka*gamma_sol*h1*1
     # poussée hydraulique 
    Heau=He-Es
    b1=He+h1-Hv
    PWeau_1=max(0,(gamma_eau)*b1)
    #Moment du aux surcharges amonts
    if dph*math.tan(phi_prime_rad)> Hv:
      
        Q=Ka*q1*1
        P=Ka*p1*1
    else :
        Q=Ka*(q1+q2)*1
        P=Ka*(p1+p2)*1
   
    
    #Combinaisons Pm
    # A l'ELU
    Pm_u_1= 1.35*(PWpp_1+ PWsol_1+ PWeau_1+P)+1.5*Q
     # A l'ELs
    Pm_e_1= PWpp_1+ PWsol_1+ PWeau_1+P+Q
    Pm_eQP_1= PWpp_1+ PWsol_1+ PWeau_1+0.3*(P+Q)
    fcm=fck+8
    Ecm=22000*(fcm/10)**0.3
    Io=(1/12)*1*Eo**3
    x=symbols('x')
    f=(x**2/(120* Ecm*Io))*(125*Pm_eQP_1**3-7*Pm_eQP_1-3*Pm_eQP_1*l**2*x+5*Pm_eQP_1*l*x**2)
    f_prime=diff(f,x)
    eq=Eq(f_prime,0)
    solutions = solve(eq,x)
    xo=max(solutions)
    f_max=f_prime.subs(x,xo)
    f_adm=(100*l)/250
    #Moment en travée (t) et en appuis(a)
    # if travee=="intermediaire":
    Melu_1_t=(Pm_u_1*l**2)/24
    Mels_1_t=(Pm_e_1*l**2)/24
    Melu_1_a=(Pm_u_1*l**2)/12
    Mels_1_a=(Pm_e_1*l**2)/12
    
   
    # else :
    # Melu_1_t=(Pm_u_1*l**2)/12
    # Mels_1_t=(Pm_e_1*l**2)/12
    # Melu_1_a=(Pm_u_1*l**2)/8
    # Mels_1_a=(Pm_e_1*l**2)/8  
    

  #Zone 4 entre Hv/3  et Hv/2
    #poussée induite par le poids propre du mur
    PWpp_4=Eo*1*gamma_b 
    PWsol_4=Ka*gamma_sol*h4*1
     # poussée hydraulique 
    Heau=He-Es
    b4=He+h4-Hv
    PWeau_4=max(0,(gamma_eau)*b4)
    #Moment du aux surcharges amonts
    if dph*math.tan(phi_prime_rad)> Hv:
      
        Q=Ka*q1*1
        P=Ka*p1*1
    else :
        Q=Ka*(q1+q2)*1
        P=Ka*(p1+p2)*1
   
    
    #Combinaisons Pm
    # A l'ELU
    Pm_u_4= 1.35*(PWpp_4+ PWsol_4+ PWeau_4+P)+1.5*Q
     # A l'ELs
    Pm_e_4= PWpp_4+ PWsol_4+ PWeau_4+P+Q
    #Moment en travée (t) et en appuis(a)
    # if travee=="intermediaire":
    Melu_4_t=(Pm_u_4*l**2)/24
    Mels_4_t=(Pm_e_4*l**2)/24 
    Melu_4_a=(Pm_u_4*l**2)/12
    Mels_4_a=(Pm_e_4*l**2)/12
    # else :
    # Melu_4_t=(Pm_u_4*l**2)/12
    # Mels_4_t=(Pm_e_4*l**2)/12
    # Melu_4_a=(Pm_u_4*l**2)/8
    # Mels_4_a=(Pm_e_4*l**2)/8      
    
     #Zone 5 entre Hv/2  et 3Hv/2
    #poussée induite par le poids propre du mur
    PWpp_5=Eo*1*gamma_b 
    PWsol_5=Ka*gamma_sol*h5*1
     # poussée hydraulique 
    Heau=He-Es
    b5=Heau+h5-Hv
    PWeau_5=max(0,(gamma_eau)*b5)
    #Moment du aux surcharges amonts
    if dph*math.tan(phi_prime_rad)> Hv:
      
        Q=Ka*q1*1
        P=Ka*p1*1
    else :
        Q=Ka*(q1+q2)*1
        P=Ka*(p1+p2)*1
   
    
    #Combinaisons Pm
    # A l'ELU
    Pm_u_5= 1.35*(PWpp_5+ PWsol_5+ PWeau_5+P)+1.5*Q
     # A l'ELs
    Pm_e_5= PWpp_5+ PWsol_5+ PWeau_5+P+Q
    #Moment en travée (t) et en appuis(a)
    # if travee=="intermediaire":
    Melu_5_t=(Pm_u_5*l**2)/24
    Mels_5_t=(Pm_e_5*l**2)/24
    Melu_5_a=(Pm_u_5*l**2)/12
    Mels_5_a=(Pm_e_5*l**2)/12
    # else :
    # Melu_5_t=(Pm_u_5*l**2)/12
    # Mels_5_t=(Pm_e_5*l**2)/12
    # Melu_5_a=(Pm_u_5*l**2)/8
    # Mels_5_a=(Pm_e_5*l**2)/8      
    
    #Zone 6 entre 3Hv/2 et Hv
    #poussée induite par le poids propre du mur
    PWpp_6=Eo*1*gamma_b 
    PWsol_6=Ka*gamma_sol*h6*1
     # poussée hydraulique 
    Heau=He-Es
    b6=He+h6-Hv
    PWeau_6=max(0,(gamma_eau)*b6)
    #Moment du aux surcharges amonts
    if dph*math.tan(phi_prime_rad)> Hv:
      
        Q=Ka*q1*1
        P=Ka*p1*1
    else :
        Q=Ka*(q1+q2)*1
        P=Ka*(p1+p2)*1
   
    
    #Combinaisons Pm
    # A l'ELU
    Pm_u_6= 1.35*(PWpp_6+ PWsol_6+ PWeau_6+P)+1.5*Q
     # A l'ELs
    Pm_e_6= PWpp_6+ PWsol_6+ PWeau_6+P+Q
    #Moment en travée (t) et en appuis(a)
    # if travee=="intermediaire":
    Melu_6_t=(Pm_u_6*l**2)/24
    Mels_6_t=(Pm_e_6*l**2)/24
    Melu_6_a=(Pm_u_6*l**2)/12
    Mels_6_a=(Pm_e_6*l**2)/12
    # else :
    # Melu_6_t=(Pm_u_6*l**2)/12
    # Mels_6_t=(Pm_e_6*l**2)/12
    # Melu_6_a=(Pm_u_6*l**2)/8
    # Mels_6_a=(Pm_e_6*l**2)/8      
    b=100
    Eo=100*Eo
    alpha_e=15

    acier1_t=calcul_acier_poutre_rectangulaire(Eo,b,Melu_1_t,Mels_1_t,fck,fyk,C,phi,ductilite)
    acier4_t=calcul_acier_poutre_rectangulaire(Eo,b,Melu_4_t,Mels_4_t,fck,fyk,C,phi,ductilite)
    acier5_t=calcul_acier_poutre_rectangulaire(Eo,b,Melu_5_t,Mels_5_t,fck,fyk,C,phi,ductilite)
    acier6_t=calcul_acier_poutre_rectangulaire(Eo,b,Melu_6_t,Mels_6_t,fck,fyk,C,phi,ductilite)
    acier1_a=calcul_acier_poutre_rectangulaire(Eo,b,Melu_1_a,Mels_1_a,fck,fyk,C,phi,ductilite)
    acier4_a=calcul_acier_poutre_rectangulaire(Eo,b,Melu_4_a,Mels_4_a,fck,fyk,C,phi,ductilite)
    acier5_a=calcul_acier_poutre_rectangulaire(Eo,b,Melu_5_a,Mels_5_a,fck,fyk,C,phi,ductilite)
    acier6_a=calcul_acier_poutre_rectangulaire(Eo,b,Melu_6_a,Mels_6_a,fck,fyk,C,phi,ductilite)
    
    As2_1_t = acier1_t['As2']
    As1_u_1_t= acier1_t['As1_u']
    As_min_1_t= acier1_t['As_min']
    As2_4_t = acier4_t['As2']
    As1_u_4_t= acier4_t['As1_u']
    As_min_4_t= acier4_t['As_min']
    As2_5_t = acier5_t['As2']
    As1_u_5_t= acier5_t['As1_u']
    As_min_5_t= acier5_t['As_min']
    As2_6_t = acier6_t['As2']
    As1_u_6_t= acier6_t['As1_u']
    As_min_6_t= acier6_t['As_min']
    As2_1_a = acier1_a['As2']
    As1_u_1_a= acier1_a['As1_u']
    As_min_1_a= acier1_a['As_min']
    As2_4_a = acier4_a['As2']
    As1_u_4_a= acier4_a['As1_u']
    As_min_4_a= acier4_a['As_min']
    As2_5_a = acier5_a['As2']
    As1_u_5_a= acier5_a['As1_u']
    As_min_5_a= acier5_a['As_min']
    As2_6_a = acier6_a['As2']
    As1_u_6_a= acier6_a['As1_u']
    As_min_6_a= acier6_a['As_min']
    
    h=Hv
    cte_1_t= Calcul_contraintes_ElLS_PR(As1_u_1_t,As2_1_t,Mels_1_t,b,h,fck,fyk,C,phi_prime,alpha_e,MF)  
    sigma_c_1_t,sigma_s_1_t=cte_1_t['sigma_c'] ,cte_1_t['sigma_s']  
    cte_4_t= Calcul_contraintes_ElLS_PR(As1_u_4_t,As2_4_t,Mels_4_t,b,h,fck,fyk,C,phi_prime,alpha_e,MF)  
    sigma_c_4_t,sigma_s_4_t=cte_4_t['sigma_c'] ,cte_4_t['sigma_s']  
    cte_5_t= Calcul_contraintes_ElLS_PR(As1_u_5_t,As2_5_t,Mels_5_t,b,h,fck,fyk,C,phi_prime,alpha_e,MF)  
    sigma_c_5_t,sigma_s_5_t=cte_5_t['sigma_c'] ,cte_5_t['sigma_s']  
    cte_6_t= Calcul_contraintes_ElLS_PR(As1_u_6_t,As2_6_t,Mels_6_t,b,h,fck,fyk,C,phi_prime,alpha_e,MF)  
    sigma_c_6_t,sigma_s_6_t=cte_6_t['sigma_c'] ,cte_6_t['sigma_s']  
    cte_1_a= Calcul_contraintes_ElLS_PR(As1_u_1_a,As2_1_a,Mels_1_a,b,h,fck,fyk,C,phi_prime,alpha_e,MF)  
    sigma_c_1_a,sigma_s_1_a=cte_1_a['sigma_c'] ,cte_1_a['sigma_s']  
    cte_4_a= Calcul_contraintes_ElLS_PR(As1_u_4_a,As2_4_a,Mels_4_a,b,h,fck,fyk,C,phi_prime,alpha_e,MF)  
    sigma_c_4_a,sigma_s_4_a=cte_4_a['sigma_c'] ,cte_4_a['sigma_s'] 
    cte_5_a= Calcul_contraintes_ElLS_PR(As1_u_5_a,As2_5_a,Mels_5_a,b,h,fck,fyk,C,phi_prime,alpha_e,MF)  
    sigma_c_5_a,sigma_s_5_a=cte_5_a['sigma_c'] ,cte_5_a['sigma_s'] 
    cte_6_a= Calcul_contraintes_ElLS_PR(As1_u_6_a,As2_6_a,Mels_6_a,b,h,fck,fyk,C,phi_prime,alpha_e,MF)  
    sigma_c_6_a,sigma_s_6_a=cte_6_a['sigma_c'] ,cte_6_a['sigma_s'] 
    
    sigma_c_adm=0.6*fck
    sigma_s_adm=0.8*fck
 
    sigma_c1,sigma_s1=max(sigma_c_1_t,sigma_c_1_a),max(sigma_s_1_t,sigma_s_1_a)
    sigma_c4,sigma_s4=max(sigma_c_4_t,sigma_c_4_a),max(sigma_s_4_t,sigma_s_4_a)
    sigma_c5,sigma_s5=max(sigma_c_5_t,sigma_c_5_a),max(sigma_s_5_t,sigma_s_5_a)
    sigma_c6,sigma_s6=max(sigma_c_6_t,sigma_c_6_a),max(sigma_s_6_t,sigma_s_6_a)
    

    return {
        'As2_1_t':round(As2_1_t,2),
        'As1_u_1_t':round(As1_u_1_t,2), 
        'As_min_1_t':round(As_min_1_t,2), 
        'As2_4_t':round(As2_4_t,2),
        'As1_u_4_t':round(As1_u_4_t,2), 
        'As_min_4_t':round(As_min_4_t,2), 
        'As2_5_t':round(As2_5_t,2),
        'As1_u_5_t':round(As1_u_5_t,2), 
        'As_min_5_t':round(As_min_5_t,2), 
        'As2_6_t':round(As2_6_t,2),
        'As1_u_6_t':round(As1_u_6_t,2), 
        'As_min_6_t':round(As_min_6_t,2), 
        'Melu_1_t':round(Melu_1_t),
        'Mels_1_t':round(Mels_1_t,2),
        'Melu_4_t':round(Melu_4_t,2),
        'Mels_4_t':round(Mels_4_t,2),
        'Melu_5_t':round(Melu_5_t,2),
        'Mels_5_t':round(Mels_5_t,2),
        'Melu_6_t':round(Melu_6_t,2),
        'Mels_6_t':round(Mels_6_t,2),
        'As2_1_a':round(As2_1_a,2),
        'As1_u_1_a':round(As1_u_1_a,2), 
        'As_min_1_a':round(As_min_1_a,2), 
        'As2_4_a':round(As2_4_a,2),
        'As1_u_4_a':round(As1_u_4_a,2), 
        'As_min_4_a':round(As_min_4_a,2), 
        'As2_5_a':round(As2_5_a,2),
        'As1_u_5_a':round(As1_u_5_a,2), 
        'As_min_5_a':round(As_min_5_a,2), 
        'As2_6_a':round(As2_6_a,2),
        'As1_u_6_a':round(As1_u_6_a,2), 
        'As_min_6_a':round(As_min_6_a,2), 
        'Melu_1_a':round(Melu_1_a),
        'Mels_1_a':round(Mels_1_a,2),
        'Melu_4_a':round(Melu_4_a,2),
        'Mels_4_a':round(Mels_4_a,2),
        'Melu_5_a':round(Melu_5_a,2),
        'Mels_5_a':round(Mels_5_a,2),
        'Melu_6_a':round(Melu_6_a,2),
        'Mels_6_a':round(Mels_6_a,2),
        'Ka':round(Ka,3),
        'e1':round(Eo,2),
        'e4':round(Eo,2),
        'e5':round(Eo,2),
        'e6':round(Eo,2),
        'sigma_c_adm':round(sigma_c_adm,2),
        'sigma_s_adm':round(sigma_s_adm,2),
        'sigma_c1':round(sigma_c1,2),
        'sigma_s1':round(sigma_s1,2),
        'sigma_c4':round(sigma_c4,2),
        'sigma_s4':round(sigma_s4,2),
        'sigma_c5':round(sigma_c5,2),
        'sigma_s5':round(sigma_s5,2),
        'sigma_c6':round(sigma_c6,2),
        'sigma_s6':round(sigma_s6,2),
        'f_max':round(f_max,3),
        'f_adm':round(f_adm,3),
    }

def Calcul_acier_talon_contrefort(MA_u,MA_s,Vd_u,Vd_s,l,Ht,Hv,He,Ls,Lt,Eo,Es,phi_prime,gamma_sol,beta,CDR,fck,fyk,C,phi, p1,q1,p2,q2,dph,ductilite,MF=1):
    """Cette fonction calcule et renvoi les sections d'acier dans le talon d'un mur de 
    soutennement en T renforcé par des contreforts régulièrement espacés;
    Le talon ne se comporte pas comme une console à cause des présences des contreforts. elle se comporte comme une dalle
    horizontale continue fixée en trois coté et soumise  aux charges au-dessous et au-dessous
  
    Args
        Ht(réel):Hauteur du mur(m)
        Hv(réel):Hauteur du voile(m)
        Eo(réel):Epaisseur sup du voile(m).
        Es(réel):Epaisseur de la semelle(m)   
        He(réel):Hauteur de la nappe d'eau(m)
        fck(réel):Résistance caractéristique du béton (MPa)
        fyk(réel):Résistance caractéristique de l'acier (MPa)
        ductility_class(caractère): Classe de ductilité: 'A', 'B', ou 'C'
        C(réel): Enrobage (mm)
        phi_prime(réel): Diamètre moyen des armatures (mm)
        gamma_sol(réel):poids volumique du sol de remblai(KN/m3)
        l(réel): distance entre deux contreforts
        travee(carractère):position de la travée étudiée(rive,intermédiare)
    
    
           """
    if CDR=="Coulé en place":
        delta=phi_prime
    else:
        delta=2*phi_prime/3
    Hv=Ht-Es
    eA_u=MA_u/Vd_u
    B_primeu=Ls-2*eA_u
    sigma_vd_u=Vd_u/B_primeu
    beta_rad = math.radians(beta)
    Er=Eo
    lamda_rad =math.atan((Er-Eo)/Hv)
    gamma_b=25
    gamma_eau=10
    delta_rad = math.radians(delta)
    beta_rad = math.radians(beta)
    delta_rad = math.radians(delta)
    phi_prime_rad = math.radians(phi_prime)
    na=math.sin(phi_prime_rad+delta_rad)*math.sin(phi_prime_rad-beta_rad)
    da=math.cos(delta_rad+lamda_rad)*math.cos(beta_rad-lamda_rad)
    np=math.sin(phi_prime_rad+delta_rad)*math.sin(phi_prime_rad+beta_rad)
    dp=math.cos(delta_rad-lamda_rad)*math.cos(beta_rad-lamda_rad)
    Ka=((math.cos(phi_prime_rad-lamda_rad))**2)/(((math.cos(lamda_rad))**2)*(math.cos(delta_rad+lamda_rad))*(1+math.sqrt(na/da))**2)
    Kp=((math.cos(phi_prime_rad+lamda_rad))**2)/(((math.cos(lamda_rad))**2)*(math.cos(delta_rad-lamda_rad))*(1+math.sqrt(np/dp))**2)
   
   #contrainte induite par le poids propre du mur
    PWpp_3=Es*1*gamma_b 
    PWsol_3=gamma_sol*(Hv+Lt*math.tan(beta))*1
     # poussée hydraulique 
    Heau=He-Es
    PWeau_3=max(0,(gamma_eau)*Heau)
    #Moment du aux surcharges amonts
    if dph*math.tan(phi_prime_rad)> Hv:
      
        Q=q1*1
        P=p1*1
    else :
        Q=(q1+q2)*1
        P=(p1+p2)*1
    
    #Combinaisons Pm
    # A l'ELU
    Pm_u_3= 1.35*(PWpp_3+ PWsol_3+ PWeau_3+P)+1.5*Q
     # A l'ELs
    Pm_e_3= PWpp_3+ PWsol_3+ PWeau_3+P+Q
    Pm_eQP_3= PWpp_3+ PWsol_3+ PWeau_3+0.3*(P+Q)
  
    fcm=fck+8
    Ecm=22000*(fcm/10)**0.3
    Io=(1/12)*1*Eo**3
    x=symbols('x')
    f=(x**2/(120* Ecm*Io))*(125*Pm_eQP_3**3-7*Pm_eQP_3-3*Pm_eQP_3*l**2*x+5*Pm_eQP_3*l*x**2)
    f_prime=diff(f,x)
    eq=Eq(f_prime,0)
    solutions = solve(eq,x)
    xo=max(solutions)
    f_max=f_prime.subs(x,xo)
    f_adm=(100*l)/250
    eA_s=MA_s/Vd_s
    B_primes=Ls-2*eA_s
    sigma_vd_s=Vd_s/B_primes
    b=100
    Es=100*Es
    e3 = 100*Es
    alpha_e=15
    
    Melu_3_t=((Pm_u_3-sigma_vd_u)*l**2)/24
    Mels_3_t=((Pm_e_3-sigma_vd_s)*l**2)/24
    Melu_3_a=((Pm_u_3-sigma_vd_u)*l**2)/12
    Mels_3_a=((Pm_u_3-sigma_vd_s)*l**2)/12
    
    acier3_t=calcul_acier_poutre_rectangulaire(Es,b,Melu_3_t,Mels_3_t,fck,fyk,C,phi,ductilite)
    acier3_a=calcul_acier_poutre_rectangulaire(Es,b,Melu_3_a,Mels_3_a,fck,fyk,C,phi,ductilite)
    
    As2_3_t = acier3_t['As2']
    As1_u_3_t= acier3_t['As1_u']
    As_min_3_t= acier3_t['As_min']
    As2_3_a = acier3_a['As2']
    As1_u_3_a= acier3_a['As1_u']
    As_min_3_a= acier3_a['As_min']
    cte3_t= Calcul_contraintes_ElLS_PR(As1_u_3_t,As2_3_t,Mels_3_t,b,e3,fck,fyk,C,phi,alpha_e,MF)  
    sigma_c3_t,sigma_s3_t=cte3_t['sigma_c'] ,cte3_t['sigma_s'] 
    cte3_a= Calcul_contraintes_ElLS_PR(As1_u_3_a,As2_3_a,Mels_3_a,b,e3,fck,fyk,C,phi,alpha_e,MF)  
    sigma_c3_a,sigma_s3_a=cte3_a['sigma_c'] ,cte3_a['sigma_s'] 
    sigma_c3,sigma_s3=max(sigma_c3_t,sigma_c3_a),max(sigma_s3_t,sigma_s3_a)
    
    return {
        'As2_3_t':round(As2_3_t,2),
        'As1_u_3_t':round(As1_u_3_t,2), 
        'As_min_3_t':round(As_min_3_t,2),  
        'Melu_3_t':round(Melu_3_t),
        'Mels_3_t':round(Mels_3_t,2),
        'As2_3_a':round(As2_3_a,2),
        'As1_u_3_a':round(As1_u_3_a,2), 
        'As_min_3_a':round(As_min_3_a,2),
        'Melu_3_a':round(Melu_3_a),
        'Mels_3_a':round(Mels_3_a,2),
        'Ka':round(Ka,3),
        'e3':round(e3,2),
        'sigma_c3':round(sigma_c3,2),
        'sigma_s3':round(sigma_s3,2),
        'f_max':round(f_max,2),
        'f_adm':round(f_adm,2),
    }

def Calcul_acier_contrefort(Ht,Hv,He,Lt,Ec,l,phi_prime,gamma_sol,beta,CDR,fck,fyk,C,phi, p1,q1,p2,q2,dph,ductilite,MF=1):    
    """Cette fonction calcule et renvoi les sections d'acier dans les contreforts d'un mur de 
    soutennement en T renforcé par des contreforts régulièrement espacés;
    
  
    Args
        Ht(réel):Hauteur du mur(m)
        Hv(réel):Hauteur du voile(m)
        Eo(réel):Epaisseur sup du voile(m).
        Es(réel):Epaisseur de la semelle(m)   
        He(réel):Hauteur de la nappe d'eau(m)
        fck(réel):Résistance caractéristique du béton (MPa)
        fyk(réel):Résistance caractéristique de l'acier (MPa)
        ductility_class(caractère): Classe de ductilité: 'A', 'B', ou 'C'
        C(réel): Enrobage (mm)
        phi_prime(réel): Diamètre moyen des armatures (mm)
        gamma_sol(réel):poids volumique du sol de remblai(KN/m3)
        l(réel): distance entre deux contreforts
           """
    if CDR=="Coulé en place":
        delta=phi_prime
    else:
        delta=2*phi_prime/3
    teta_rad=math.atan(Hv/Lt)
    hc=Lt*math.sin(teta_rad)
    beta_rad = math.radians(beta)
    delta_rad = math.radians(delta)
    phi_prime_rad=math.radians(phi_prime)
    lamda_rad=0
    delta_sol=max(beta,phi_prime/3)
    delta_surch=max(beta,phi_prime/3)
    delta_sol_rad = math.radians(delta_sol)
    delta_surch_rad=math.radians(delta_surch)
    na=math.sin(phi_prime_rad+delta_rad)*math.sin(phi_prime_rad-beta_rad)
    da=math.cos(delta_rad+lamda_rad)*math.cos(beta_rad-lamda_rad)
    np=math.sin(phi_prime_rad+delta_rad)*math.sin(phi_prime_rad+beta_rad)
    dp=math.cos(delta_rad-lamda_rad)*math.cos(beta_rad-lamda_rad)
    Ka=((math.cos(phi_prime_rad-lamda_rad))**2)/(((math.cos(lamda_rad))**2)*(math.cos(delta_rad+lamda_rad))*(1+math.sqrt(na/da))**2)
    Kp=((math.cos(phi_prime_rad+lamda_rad))**2)/(((math.cos(lamda_rad))**2)*(math.cos(delta_rad  -lamda_rad))*(1+math.sqrt(np/dp))**2)
    gamma_b=25
    gamma_eau=10
    Peau=(1/2)*(gamma_eau)*(He)**2  #poussée de l'eau
    Pa=(1/2)*Ka*gamma_sol*(Ht+Lt*math.tan(beta_rad))**2#Force de poussée
    Pah=Pa*math.cos(delta_sol_rad)
    Pav=Pa*math.sin(delta_sol_rad)
   
    
    #Poussées du aux surcharges amont 
    if dph*math.tan(phi_prime_rad)> Hv:            #Poussées du aux surcharges
        Q=Ka*q1*(Ht+Lt*math.tan(beta_rad))
        P=Ka*p1*(Ht+Lt*math.tan(beta_rad))
    else :
        Q=Ka*(q1+q2)*(Ht+Lt*math.tan(beta_rad))
        P=Ka*(p1+p2)*(Ht+Lt*math.tan(beta_rad))
    
    MPeau=(He/3)*Peau*l
    MPah=Pah*l*(Ht+Lt*math.tan(beta_rad))/3
    MQ=(Ht/2)*Q*l
    MP=(Ht/2)*P*l
    Melu_2=1.35*(MPah+MPeau+MP)+1.5*(MQ)
    Mels_2=MPah+MPeau+MP+MQ
    
    hc=100*hc
    Ec=100*Ec
    alpha_e=15
    aciers=calcul_acier_poutre_rectangulaire(hc,Ec,Melu_2,Mels_2,fck,fyk,C,phi,ductilite)
    As2_2 = aciers['As2']
    As1_u_2 = aciers['As1_u']
    As_min_2 = aciers['As_min']
    cte2= Calcul_contraintes_ElLS_PR(As1_u_2,As2_2,Mels_2,Ec,hc,fck,fyk,C,phi,alpha_e,MF)  
    sigma_c2,sigma_s2=cte2['sigma_c'] ,cte2['sigma_s'] 
    sigma_c3,sigma_s3=max(sigma_c2,sigma_c2),max(sigma_s2,sigma_s2)
    
    return {
        'As2_2':round(As2_2,2),
        'As1_u_2':round(As1_u_2,2), 
        'As_min_2':round(As_min_2,2),  
        'Ka':round(Ka,3),
        'sigma_c7':round(sigma_c2,2),
        'sigma_s7':round(sigma_s2,2),
        'e7':round(Ec,2)
    }

# res = Calcul_acier_patin(MA_u=331.5, MA_s=268.5, Vd_u=150.1, Vd_s=99.48, Es=0.5, Ls=3, Lp=0.8, gamma_sol=20, fck=25, fyk=500, C=30, phi=20, p=10.5, q=2.5, ductilite='A')
# print(res)                                                                     