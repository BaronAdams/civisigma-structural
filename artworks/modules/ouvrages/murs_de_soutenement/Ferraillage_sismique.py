import math
from pathlib import Path
import sys
# current_dir = Path(__file__).parent
# sys.path.append(str(current_dir.parent.parent.parent))
from artworks.modules.normes.eurocodes.EC2.flexion import calcul_mu_ab
from artworks.modules.normes.eurocodes.EC2.flexion import calcul_acier_poutre_rectangulaire
def Calcul_ferraillage_sismique_voile_mur_poids(fck,fyk,C,ductilite,phi,Kp,Ple,Ht,Hsv,He,Ls,Lt,Eo,Es,Er,beta,phi_prime,phi_f,Cu_k,gamma_sol,q1,p1,q2,p2,p,q,dph,CDR,S,agr,gamma_I,r,a_s,b_s,c,d,e,f,m1,K,K_prime,Ct,Cm,C_prime_M,beta_sis,gamma_sis,gamma_Rd,PCB=1):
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
        p2(réel):Surchage permanente en amont du mur(KN/m²)
        p2(réel):Surchage permanente éventuele à une distance dph du mur(KN/m²)
        """
    
    if CDR=="Coulé en place":
        delta=phi_prime
    else:
        delta=2*phi_prime/3
    beta_rad = math.radians(beta)
    delta_rad = math.radians(delta)
    phi_prime_rad = math.radians(phi_prime)
        
    gamma_b=25
    gamma_eau=10
    Hv=Ht-Es
    Lp=Ls-(Lt+Er)
    lamda_rad =math.atan((Er-Eo)/Hv)      
    b=Hv*math.tan(lamda_rad)
    A=Ls
    Ple=1000*Ple
    q_net=Kp*Ple 
    N_max=A*q_net/1.2   #Capacité portante ultime du mur sous charge verticale centrée selon la norme NF-P 94-261
    g=9.81  #Accélération de la pezsanteur (m/s²)
    ST=1 #Coéfficient d'amplification .
    ag=gamma_I*agr  # accélération du sol
          #Coéfficient sismique horizontale et verticale
    Kh=(ag*ST*S)/(g*r)
    Kv=0.5*Kh    
    Kv_a=(-1)*0.5*Kh #pour séisme ascendant
    Kv_d=(+1)*0.5*Kh #pour séisme descendant
     
    gamma_phi_prime_pr=1.25  #Facteur partiel sur l'angle de frottement
    phi_prime_pr_d_rad= math.atan((math.tan(phi_prime_rad))/gamma_phi_prime_pr)
    teta_rad_a=math.atan((Kh)/(1+Kv_a))
    teta_rad_d=math.atan((Kh)/(1+Kv_d))
    delta_d_rad= math.atan((math.tan(delta_rad))/gamma_phi_prime_pr)
    if Er==Eo:
         psi_rad=math.pi/2
    else:
         psi_rad=math.atan(Hv/(Er-Eo))
         
    if beta_rad<=phi_prime_pr_d_rad-teta_rad_a:
         z1=math.sin(phi_prime_pr_d_rad+delta_d_rad)*math.sin(phi_prime_pr_d_rad-beta_rad-teta_rad_a)
         z2=math.sin(psi_rad-teta_rad_a-delta_d_rad)*math.sin(psi_rad+beta_rad)
         z3=math.cos(teta_rad_a)*((math.sin(psi_rad))**2)*(math.sin(psi_rad-teta_rad_a-delta_d_rad))
         z4=(1+math.sqrt(z1/z2))**2   
         z5=(math.sin(psi_rad+phi_prime_pr_d_rad-teta_rad_a))**2
         K_a=(z5)/(z3*z4)
    else:
        z3=math.cos(teta_rad_a)*((math.sin(psi_rad))**2)*(math.sin(psi_rad-teta_rad_a-delta_d_rad))
        z5=(math.sin(psi_rad+phi_prime_pr_d_rad-teta_rad_a))**2
        K_a=z5/z3
          
    if beta_rad<=phi_prime_pr_d_rad-teta_rad_d:
         z1=math.sin(phi_prime_pr_d_rad+delta_d_rad)*math.sin(phi_prime_pr_d_rad-beta_rad-teta_rad_d)
         z2=math.sin(psi_rad-teta_rad_d-delta_d_rad)*math.sin(psi_rad+beta_rad)
         z3=math.cos(teta_rad_d)*((math.sin(psi_rad))**2)*(math.sin(psi_rad-teta_rad_d-delta_d_rad))
         z4=(1+math.sqrt(z1/z2))**2   
         z5=(math.sin(psi_rad+phi_prime_pr_d_rad-teta_rad_d))**2
         K_d=(z5)/(z3*z4)
    else:
        z3=math.cos(teta_rad_d)*((math.sin(psi_rad))**2)*(math.sin(psi_rad-teta_rad_d-delta_d_rad))
        z5=(math.sin(psi_rad+phi_prime_pr_d_rad-teta_rad_d))**2
        K_d=z5/z3
     
      #Détermination de la poussée dynamique globale
      
    y=math.asin((math.sin(beta_rad))/math.sin(phi_prime_rad))
    teta= 45+phi_prime/2+(y-beta)/2
    teta_rad=math.radians(teta)
    if Hv <= Lt*math.tan(teta_rad):
        delta_sol=beta
        delta_surch=max(beta,phi_prime_pr_d_rad/3)
    else:
        delta_o=max(beta,(2/3)*phi_prime_pr_d_rad)
        delta_sol= beta +(delta_o-beta)*(1-(Lt*math.tan(teta_rad))/Hv)**2
        delta_surch=delta_sol 
    delta_sol_rad = math.radians(delta_sol)
    gamma_etoile=gamma_sol
    Ews=(1/2)*gamma_eau*He**2
    Ewd=(7/12)*Kh*gamma_eau*He**2
    Ed_a=(1/2)*gamma_etoile*(1+Kv_a)*K_a*(Ht+Lt*math.tan(beta_rad))**2 +Ews+Ewd
    Ed_d=(1/2)*gamma_etoile*(1+Kv_d)*K_d*(Ht+Lt*math.tan(beta_rad))**2 +Ews+Ewd
    na=math.sin(phi_prime_pr_d_rad+delta_d_rad)*math.sin(phi_prime_pr_d_rad-beta_rad)
    da=math.cos(delta_d_rad+lamda_rad)*math.cos(beta_rad-lamda_rad)
    np=math.sin(phi_prime_pr_d_rad+delta_d_rad)*math.sin(phi_prime_pr_d_rad+beta_rad)
    dp=math.cos(delta_d_rad-lamda_rad)*math.cos(beta_rad-lamda_rad)
    ka=((math.cos(phi_prime_pr_d_rad-lamda_rad))**2)/(((math.cos(lamda_rad))**2)*(math.cos(delta_d_rad+lamda_rad))*(1+math.sqrt(na/da))**2)
    kp=((math.cos(phi_prime_pr_d_rad+lamda_rad))**2)/(((math.cos(lamda_rad))**2)*(math.cos(delta_d_rad-lamda_rad))*(1+math.sqrt(np/dp))**2)
   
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
                    #DANS LA SECTION S1
    #Moment induit par le poids propre du mur
    He=He-Es
    b1=He+h1-Hv
    Ews_1=max(0,(1/2)*(gamma_eau)*(b1)**2)
    Ewd_1=(7/12)*Kh*gamma_eau*b1**2
    Ed_a=(1/2)*gamma_etoile*(1+Kv_a)*K_a*(Ht+Lt*math.tan(beta_rad))**2 +Ews_1+Ewd
    Ed_d=(1/2)*gamma_etoile*(1+Kv_d)*K_d*(Ht+Lt*math.tan(beta_rad))**2 +Ews_1+Ewd
    Pa_1=(1/2)*ka*gamma_sol*(h1)**2
    Fa_sta_1=Pa_1
    Fa_dyn_d=Ed_d-Fa_sta_1
    Fa_dyn_a=Ed_a-Fa_sta_1
    Fa_dyn_1=max(Fa_dyn_a,Fa_dyn_d)
    Wpp_1=(Eo+e1)*(h1/2)*gamma_b 
    Fh_Wpp_1=Kh*Wpp_1
    MFa_sta_1= Fa_sta_1*(h1/3)
    MFa_dyn_1=Fa_dyn_1*(h1/2)
    Mpp_1=(h1/2)*Wpp_1
    MFh1=(h1/2)*Fh_Wpp_1
    #MFa_dyn_1=Fa_dyn_1*(h1/2)
    
    #Moment du aux surcharges amonts
    if dph*math.tan(phi_prime_rad)> Hv:
      
        Q=ka*q1*h1
        P=ka*p1*h1
    else :
        Q=ka*(q1+q2)*h1
        P=ka*(p1+p2)*h1
    FhQ=Kh*Q
    MQ=Q*(h1/2)
    MP=P*(h1/2)
    MFhQ=FhQ*(h1/2)
    
    #Combinaisons
    Melu_s1=1.35*(Mpp_1+MFa_sta_1+MFa_dyn_1+ MFh1+MP)+1.5*(MQ+MFhQ)    
    Mels_s1=1.35*(Mpp_1+MFa_sta_1+MFa_dyn_1+ MFh1+MP)+1.5*(MQ+MFhQ) 
      
        
                     #DANS LA SECTION S4
    #Moment induit par le poids propre du mur
    He=He-Es
    b4=He+h4-Hv
    Ews_4=max(0,(1/2)*(gamma_eau)*(b4)**2)
    Ewd_4=(7/12)*Kh*gamma_eau*b4**2
    Ed_a=(1/2)*gamma_etoile*(1+Kv_a)*K_a*(Ht+Lt*math.tan(beta_rad))**2 +Ews_4+Ewd
    Ed_d=(1/2)*gamma_etoile*(1+Kv_d)*K_d*(Ht+Lt*math.tan(beta_rad))**2 +Ews_4+Ewd
    Pa_4=(1/2)*ka*gamma_sol*(h4)**4
    Fa_sta_4=Pa_4
    Fa_dyn_d=Ed_d-Fa_sta_4
    Fa_dyn_a=Ed_a-Fa_sta_4
    Fa_dyn_4=max(Fa_dyn_a,Fa_dyn_d)
    Wpp_4=(Eo+e4)*(h4/2)*gamma_b 
    Fh_Wpp_4=Kh*Wpp_4
    MFa_sta_4= Fa_sta_4*(h4/3)
    MFa_dyn_4=Fa_dyn_4*(h4/2)
    Mpp_4=(h4/2)*Wpp_4
    MFh4=(h4/2)*Fh_Wpp_4
    #MFa_dyn_4=Fa_dyn_4*(h4/4)
    
    #Moment du aux surcharges amonts
    if dph*math.tan(phi_prime_rad)> Hv:
      
        Q=ka*q1*h4
        P=ka*p1*h4
    else :
        Q=ka*(q1+q1)*h4
        P=ka*(p1+p1)*h4
    FhQ=Kh*Q
    MQ=Q*(h4/2)
    MP=P*(h4/2)
    MFhQ=FhQ*(h4/2)
    
    #Combinaisons
    Melu_s4=1.35*(Mpp_4+MFa_sta_4+MFa_dyn_4+ MFh4+MP)+1.5*(MQ+MFhQ)    
    Mels_s4=Mpp_4+MFa_sta_4+MFa_dyn_4+ MFh4+MP+MQ+MFhQ
    
                         #DANS LA SECTION S5
    #Moment induit par le poids propre du mur
    He=He-Es
    b5=He+h5-Hv
    Ews_5=max(0,(1/2)*(gamma_eau)*(b5)**2)
    Ewd_5=(7/12)*Kh*gamma_eau*b5**2
    Ed_a=(1/2)*gamma_etoile*(1+Kv_a)*K_a*(Ht+Lt*math.tan(beta_rad))**2 +Ews_5+Ewd
    Ed_d=(1/2)*gamma_etoile*(1+Kv_d)*K_d*(Ht+Lt*math.tan(beta_rad))**2 +Ews_5+Ewd
    Pa_5=(1/2)*ka*gamma_sol*(h5)**5
    Fa_sta_5=Pa_5
    Fa_dyn_d=Ed_d-Fa_sta_5
    Fa_dyn_a=Ed_a-Fa_sta_5
    Fa_dyn_5=max(Fa_dyn_a,Fa_dyn_d)
    Wpp_5=(Eo+e5)*(h5/2)*gamma_b 
    Fh_Wpp_5=Kh*Wpp_5
    MFa_sta_5= Fa_sta_5*(h5/3)
    MFa_dyn_5=Fa_dyn_5*(h5/2)
    Mpp_5=(h5/2)*Wpp_5
    MFh5=(h5/2)*Fh_Wpp_5
    #MFa_dyn_5=Fa_dyn_5*(h5/5)
    
    #Moment du aux surcharges amonts
    if dph*math.tan(phi_prime_rad)> Hv:
      
        Q=ka*q1*h5
        P=ka*p1*h5
    else :
        Q=ka*(q1+q1)*h5
        P=ka*(p1+p1)*h5
    FhQ=Kh*Q
    MQ=Q*(h5/2)
    MP=P*(h5/2)
    MFhQ=FhQ*(h5/2)
    
    #Combinaisons
    Melu_s5=1.35*(Mpp_5+MFa_sta_5+MFa_dyn_5+ MFh5+MP)+1.5*(MQ+MFhQ)    
    Mels_s5=Mpp_5+MFa_sta_5+MFa_dyn_5+ MFh5+MP+MQ+MFhQ
    
    
                         #DANS LA SECTION S6
    #Moment induit par le poids propre du mur
    He=He-Es
    b6=He+h6-Hv
    Ews_6=max(0,(1/2)*(gamma_eau)*(b6)**2)
    Ewd_6=(7/12)*Kh*gamma_eau*b6**2
    Ed_a=(1/2)*gamma_etoile*(1+Kv_a)*K_a*(Ht+Lt*math.tan(beta_rad))**2 +Ews_6+Ewd
    Ed_d=(1/2)*gamma_etoile*(1+Kv_d)*K_d*(Ht+Lt*math.tan(beta_rad))**2 +Ews_6+Ewd
    Pa_6=(1/2)*ka*gamma_sol*(h6)**6
    Fa_sta_6=Pa_6
    Fa_dyn_d=Ed_d-Fa_sta_6
    Fa_dyn_a=Ed_a-Fa_sta_6
    Fa_dyn_6=max(Fa_dyn_a,Fa_dyn_d)
    Wpp_6=(Eo+e6)*(h6/2)*gamma_b 
    Fh_Wpp_6=Kh*Wpp_6
    MFa_sta_6= Fa_sta_6*(h6/3)
    MFa_dyn_6=Fa_dyn_6*(h6/2)
    Mpp_6=(h6/2)*Wpp_6
    MFh6=(h6/2)*Fh_Wpp_6
    #MFa_dyn_6=Fa_dyn_6*(h6/6)
    
    #Moment du aux surcharges amonts
    if dph*math.tan(phi_prime_rad)> Hv:
      
        Q=ka*q1*h6
        P=ka*p1*h6
    else :
        Q=ka*(q1+q1)*h6
        P=ka*(p1+p1)*h6
    FhQ=Kh*Q
    MQ=Q*(h6/2)
    MP=P*(h6/2)
    MFhQ=FhQ*(h6/2)
    
    #Combinaisons
    Melu_s6=1.35*(Mpp_6+MFa_sta_6+MFa_dyn_6+ MFh6+MP)+1.5*(MQ+MFhQ)    
    Mels_s6=Mpp_6+MFa_sta_6+MFa_dyn_6+ MFh6+MP+MQ+MFhQ
   
    #Conversion des épaisseurs en cm
    e1=100*e1
    e4=100*e4
    e5=100*e5 
    e6=100*e6
    b=100
     
    acier1=calcul_acier_poutre_rectangulaire(e1,b,Melu_s1,Mels_s1,fck,fyk,C,phi,ductilite)
    As2_1,As1_u_1,As_min_1=acier1['As1'],acier1['As1_u'],
    acier4=calcul_acier_poutre_rectangulaire(e4,b,Melu_s4,Mels_s4,fck,fyk,C,phi,ductilite)
    As2_4,As1_u_4,As_min_4=acier4['As2'],acier4['As1_u'],
    acier5=calcul_acier_poutre_rectangulaire(e5,b,Melu_s5,Mels_s5,fck,fyk,C,phi,ductilite)
    As2_5,As1_u_5,As_min_5=acier5['As2'],acier5['As1_u'],
    acier6=calcul_acier_poutre_rectangulaire(e6,b,Melu_s6,Mels_s6,fck,fyk,C,phi,ductilite)
    As2_6,As1_u_6,As_min_6=acier6['As2'],acier6['As1_u'],
    return {
        'As2_1':round(As2_1,2),
        'As1_u_1':round(As1_u_1,2), 
        'As_min_1':round(As_min_1,2), 
        'As2_4':round(As2_4,2),
        'As1_u_4':round(As1_u_4,2), 
        'As_min_4':round(As_min_4,2), 
        'As2_5':round(As2_5,2),
        'As1_u_5':round(As1_u_5,2), 
        'As_min_5':round(As_min_5,2), 
        'As2_6':round(As2_6,2),
        'As1_u_6':round(As1_u_6,2), 
        'As_min_6':round(As_min_6,2), 
        'Melu_1':round(Melu_s1),
        'Mels_1':round(Mels_s1,2),
        'Melu_4':round(Melu_s4,2),
        'Mels_4':round(Mels_s4,2),
        'Melu_5':round(Melu_s5,2),
        'Mels_5':round(Mels_s5,2),
        'Melu_6':round(Melu_s6,2),
        'Mels_6':round(Mels_s6,2),
        'Ka':round(ka,3)
    }

# res =Calcul_ferraillage_sismique_voile_mur_poids(4.65,0.2,0.35,0.35,1,15,20,30,20,25,500,40,20,2.5,1.5,0,0,0,"A")   

# print("res:",res)

def Calcul_acier_patin(MA_u, MA_s, Vd_u, Vd_s, Es, Ls, Lp, gamma_sol, fck, fyk, C, phi, p, q, ductilite):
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
    sigm_vd_u = Vd_u/B_primeu
    Melu_2 = (sigm_vd_u*Lp**2)/2
    
    eA_s = MA_s/Vd_s
    B_primes = Ls-2*eA_s
    sigm_vd_s = Vd_s/B_primes
    Mels_2 = (sigm_vd_s*Lp**2)/2
    
    b = 1
    e2 = Es
    acier2=calcul_acier_poutre_rectangulaire(e2,b,Melu_2,Mels_2,fck,fyk,C,phi,ductilite)
    As2_2,As1_u_2,As_min_2=acier2['As2'],acier2['As1_u'],
    
    return{
        'As2_2':round(As2_2,2),
        'As1_u_2':round(As1_u_2,2), 
        'As_min_2':round(As_min_2,2)
    }
    
    
def Calcul_acier_talon(MA_u,MA_s,Ht,Hv,He,Vd_u,Vd_s,Es,Er,Eo,Ls,Lt,gamma_sol,fck,fyk,C,phi,beta,ductilite, p1,p2,q1,q2,dph):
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
   
    eA_u=MA_u/Vd_u
    B_primeu=Ls-2*eA_u
    sigma_vd_u=Vd_u/B_primeu
    beta_rad = math.radians(beta)
    lamda_rad =math.atan((Er-Eo)/Hv)
    gamma_b=25
    gamma_eau=10
    Hv=Ht-Es
    b=Er-Eo
    W7=(Lt/2)*(Hv+b*math.tan(beta_rad)+Hv+(Lt+b)*math.tan(beta_rad))*gamma_sol
    W8=(Hv+b*math.tan(beta_rad))*(b/2)*gamma_sol
    W_sol=(W7+W8)/Lt
    s=max(He-Es,0)
    x=s*math.tan(lamda_rad)
    Weau=(((Lt+Lt+x)*(s/2))*gamma_eau)/Lt
    #surchages
    if dph<Lt:
        WQ=(q1+q2)
        WP=p1+p2
    else:
        WQ=q1
        WP=p1
            
    
    sigma_t_u=1.35(W_sol+Weau+WP)+1.5*WQ
    sigma_t_s=W_sol+Weau+WP+WQ
   
    Melu_3=sigma_t_u*(Lt**2)/2-sigma_vd_u*((max(0,2*eA_u-(Ls-Lt)))**2)/2
    eA_s=MA_s/Vd_s
    B_primes=Ls-2*eA_s
    sigma_vd_s=Vd_s/B_primes
    Mels_3=sigma_t_s*(Lt**2)/2-sigma_vd_s*((max(0,2*eA_s-(Ls-Lt)))**2)/2
    b=1
    e3=Es
    acier3=calcul_acier_poutre_rectangulaire(e3,b,Melu_3,Mels_3,fck,fyk,C,phi,ductilite)
    As2_3,As1_u_3,As_min_3=acier3['As2'],acier3['As1_u'],
    
    return{
        'As2_3':round(As2_3,3),
        'As1_u_3':round(As1_u_3,3), 
        'As_min_3':round(As_min_3,2)
    }    

    
    
    
    
    

    
    
    
