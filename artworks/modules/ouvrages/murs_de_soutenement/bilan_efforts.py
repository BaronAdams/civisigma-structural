import math
import sys
from pathlib import Path
# current_dir = Path(__file__).parent
# sys.path.append(str(current_dir))
from artworks.modules.ouvrages.murs_de_soutenement.Verification_glissement import Calcul_Rpd_Rhd
from artworks.modules.ouvrages.murs_de_soutenement.Capacite_portante import Calcul_capacite_portante_SF
from artworks.modules.ouvrages.murs_de_soutenement.Limite_excentrement import Limite_excentrement
from artworks.modules.ouvrages.murs_de_soutenement.Calcul_du_tassement import Calcul_tassement_semelle_filante
from artworks.modules.ouvrages.murs_de_soutenement.verification_renversement import verification_renversement
from artworks.modules.ouvrages.murs_de_soutenement.Verifications_sismique import Verification_sismique

def bilan_effort_mur_poids_L_T(L,Ht,Hsv,He,Ls,Lt,Eo,Es,Er,beta,phi,Cu,phi_f,Cu_f,gamma_sol,q1,p1,q2,p2,p,q,dph,CDD,CDR,PCB,d,beta_i,a1,b1,c1,Kpo,Kp_max,alpha,pl1,pl2,pl3,pl4,pl5,pl6,pl7,pl8,pl9,pl10,pl11,pl12,pl13,pl14,pl15,pl16,E1,E2,E3,E4,E5,E6,E7,E8,E9,E10,E11,E12,E13,E14,E15,E16):
    """Cette fonction calcule et renvois tout les éfforts agissant 
    sur le mur poids, en T ou en L ainsi que tout les moments associés.
 
    Args:
        Ht(réel):Hauteur du mur(m)
        Hsv(réel):Hauteur du sol en aval(m)
        He(réel):Hauteur de la nappe d'eau(m)
        Ls(réel):Largeur de la semelle(m)
        Eo(réel):Epaisseur sup du voile(m)
        Er(réel):Epaisseur inf du voile(m)
        Es(réel):Epaisseur de la semelle(m)
        Lt(réel):Largeur du talon(m)
        beta(réel):inclinaison du terrain(°)
        gamma_sol(réel):poids volumique du sol de remblai(KN/m3)
        gamma_sol_dej(réel):poids volumique déjaugé du sol de remblai(KN/m3)
        phi(réel):Angle de frottement interne du sol de remblai(°)
        delta(réel): Angle de frotement mur_sol(°)
        q1(réel):Surchage d'exploitation en amont du mur(KN/m²)
        q2(réel):Surchage d'exploitation éventuele à une distance dph du mur(KN/m²)
        p2(réel):Surchage permanente en amont du mur(KN/m²)
        p2(réel):Surchage permanente éventuele à une distance dph du mur(KN/m²)
        p(réel):Surchage permanente en aval du mur(KN/m²)
        q(réel):Surchage d'exploitation en aval du mur (KN/m²)
        a1,b1,c1,Kpo,Kp_max: Coéfficients pour le calcul du facteur de portance
        alpha(réel): Coéfficient rhéologique que dépendant du type de sol.
        """
    
    if CDR=="Coulé en place":
        delta=phi
    else:
        delta=2*phi/3
    beta_rad = math.radians(beta)
    delta_rad = math.radians(delta)    
    phi_rad = math.radians(phi)
    
    gamma_b=25
    gamma_eau=10
    Hv=Ht-Es
    Lp=Ls-(Lt+Er)
    lamda_rad =math.atan((Er-Eo)/Hv)
    b=Hv*math.tan(lamda_rad)
    W1=Hv*Eo*gamma_b
    W2=(1/2)*b*Hv*gamma_b
    W3=Lt*Es*gamma_b
    W4=Er*Es*gamma_b
    W5=Lp*Es*gamma_b
    W6=Lp*(Hsv-Es)*gamma_sol
    W7= (Lt/2)*(Hv+b*math.tan(beta_rad)+Hv+(Lt+b)*math.tan(beta_rad))*gamma_sol
    W8=(Hv+b*math.tan(beta_rad))*(b/2)*gamma_sol
    #inclinaison des ations de poussée sur l'écran fictif
    
    y=math.asin((math.sin(beta_rad))/math.sin(phi_rad))
    teta= 45+phi/2+(y-beta)/2
    teta_rad=math.radians(teta)
    if Hv <= Lt*math.tan(teta_rad):
        delta_sol=beta
        delta_surch=max(beta,phi/3)
    else:
        delta_o=max(beta,(2/3)*phi)
        delta_sol= beta +(delta_o-beta)*(1-(Lt*math.tan(teta_rad))/Hv)**2
        delta_surch=delta_sol
    
    #delta_sol=max(beta,phi/3)
    #delta_surch=max(beta,phi/3)
    delta_sol_rad = math.radians(delta_sol)
    delta_surch_rad=math.radians(delta_surch)
    na=math.sin(phi_rad+delta_rad)*math.sin(phi_rad-beta_rad)
    da=math.cos(delta_rad+lamda_rad)*math.cos(beta_rad-lamda_rad)
    np=math.sin(phi_rad+delta_rad)*math.sin(phi_rad+beta_rad)
    dp=math.cos(delta_rad-lamda_rad)*math.cos(beta_rad-lamda_rad)
    Ka=((math.cos(phi_rad-lamda_rad))**2)/(((math.cos(lamda_rad))**2)*(math.cos(delta_rad+lamda_rad))*(1+math.sqrt(na/da))**2)
    Kp=((math.cos(phi_rad+lamda_rad))**2)/(((math.cos(lamda_rad))**2)*(math.cos(delta_rad  -lamda_rad))*(1+math.sqrt(np/dp))**2)
    
    Weau=Lt*1*gamma_eau    #poids de l'eau sur talon
    Peau=(1/2)*(gamma_eau)*(He)**2  #poussée de l'eau 
    Pa=(1/2)*Ka*gamma_sol*(Ht+Lt*math.tan(beta_rad))**2#Force de poussée
    Pah=Pa*math.cos(delta_sol_rad)
    Pav=Pa*math.sin(delta_sol_rad)
    if PCB:
        Pp=Kp*gamma_sol*((Hsv)/2)**2 #Force de butée
    else:
        Pp=0
    #Poussées du aux surcharges amont 
    if dph*math.tan(phi_rad)> Hv:            #Poussées du aux surcharges
        Q=Ka*q1*(Ht+Lt*math.tan(beta_rad))
        P=Ka*p1*(Ht+Lt*math.tan(beta_rad))
    else :
        Q=Ka*(q1+q2)*(Ht+Lt*math.tan(beta_rad))
        P=Ka*(p1+p2)*(Ht+Lt*math.tan(beta_rad))
    #Surcharge sur bloc monolitique sur talon
    if dph<Lt+b:
       Wq1=(q1)*(Lt+b)+q2*(Lt+b-dph)
       Wp1=p1*(Lt+b)+p2*(Lt+b-dph)
    else:
         Wq1=(q1)*(Lt+b)
         Wp1=p1*(Lt+b)
    #Poussées du aux surcharges aval
    if PCB:
       Q_av=Kp*q*Hsv
       P_av=Kp*p*Hsv
    else:
        Q_av=0
        P_av=0
    #Surcharge sur bloc monolitique sur patin
    if PCB:
         Wq=q*Lp
         Wp=p*Lp
    else:
        Wq=0
        Wp=0
    #Bras de levier Pour le calcul des moment au point A
    d1= Lp + Eo/2
    d2=Lp+Eo+b/3
    d3=Ls-Lt/2
    d4= Lp+Er/2
    d5=Lp/2
    d6=Lp/2
    d7=Ls-Lt/2
    d8=Lp+Er-b/3
    dpah=(1/3)*(Ht+(Lt+b)*math.tan(beta_rad))
    dpav=Ls
    dWeau=Ls-Lt/2
    dpeau=He/3
    dpph=Hsv/3
    dQ=(1/2)*(Ht+Lt*math.tan(beta_rad))
    dP=(1/2)*(Ht+Lt*math.tan(beta_rad))
    dWq1=d3
    dWp1=d3
    dWq=d5
    dWp=d5
    dQ_av=dpph
    dP_av=dpph
    
    
     #Bras de levier Pour le calcul des moment au point O
    x1=Ls/2-d1
    x2=(Ls/2)-d2
    x3=Ls/2-d3
    x4= Ls/2-d4
    x5=Ls/2-d5
    x6=Ls/2-d6
    x7=Ls/2-d7
    x8=Ls/2-d8
    xpah=(1/3)*(Ht+(Lt+b)*math.tan(beta_rad))
    xpav=Ls/2
    xWeau=Lt/2
    xpeau=He/3
    xpph=Hsv/3
    xQ=(1/2)*(Ht+Lt*math.tan(beta_rad))
    xP=(1/2)*(Ht+Lt*math.tan(beta_rad))
    xWq1=x3
    xWp1=x3
    xWq=x5
    xWp=x5
    xQ_av=xpph
    xP_av=xpph
    #Moments par rapport au point A
    
    Md1= -d1*W1
    Md2=-d2*W2
    Md3=-d3*W3
    Md4= -d4*W4
    Md5=-d5*W5
    Md6=-d6*W6
    Md7=-d7*W7
    Md8=-d8*W8
    Mdpph=-(Hsv/3)*Pp
    Mdpav=-Ls*Pav
    Mdpah=(1/3)*(Ht+Lt*math.tan(beta_rad))*Pah
    MdWeau=Weau*dWeau
    Mdpeau=(He/3)*Peau
    MdQ =dQ*Q
    MdP=dP*P
    MdWq1=-d4*Wq1
    MdWp1=-d4*Wp1
    MdWq=-d3*Wq
    MdWp=-d3*Wp
    MdQ_av=-dpph*Q_av
    MdP_av=-dpph*P_av
    #Verification renversement
    # ELU1
    Md_u1_1= -d1*W1
    Md_u1_2=-d2*W2
    Md_u1_3=-d3*W3
    Md_u1_4= -d4*W4
    Md_u1_5=-d5*W5
    Md_u1_6=-d6*W6
    Md_u1_7=-d7*W7
    Md_u1_8=-d8*W8
    Md_u1_pph=-1.35*(Hsv/3)*Pp
    Md_u1_pav=-1.35*Ls*Pav
    Md_u1_pah=(1/3)*(Ht+Lt*math.tan(beta_rad))*Pah
    Md_u1_Weau=-Weau*dWeau
    Md_u1_peau=1.2*(He/3)*Peau
    Md_u1_Q =1.35*dQ*Q
    Md_u1_P=1.35*dP*P
    Md_u1_Wq1=-d4*Wq1
    Md_u1_Wp1=-d4*Wp1
    Md_u1_Wq=-d3*Wq
    Md_u1_Wp=-d3*Wp
    Md_u1_Q_av=-1.35*dpph*Q_av
    Md_u1_P_av=-1.35*dpph*P_av
    
    Mstb_u1= abs(Md_u1_1+ Md_u1_2+ Md_u1_3+ Md_u1_4+ Md_u1_5+ Md_u1_6+ Md_u1_7+Md_u1_8+Md_u1_pph+Md_u1_pav+Md_u1_Weau+ Md_u1_Wq1+  Md_u1_Wp1+Md_u1_Wq+ Md_u1_Wp)
    Mdstb_u1=abs(Md_u1_pah+Md_u1_peau+ Md_u1_Q+Md_u1_P+Md_u1_Q_av+Md_u1_P_av)
        
    # ELU2
    Md_u2_1= -1.35*d1*W1
    Md_u2_2=-1.35*d2*W2
    Md_u2_3=-1.35*d3*W3
    Md_u2_4= -1.35*d4*W4
    Md_u2_5=-1.35*d5*W5
    Md_u2_6=-1.35*d6*W6
    Md_u2_7=-1.35*d7*W7
    Md_u2_8=-1.35*d8*W8
    Md_u2_pph=-(Hsv/3)*Pp
    Md_u2_pav=-Ls*Pav
    Md_u2_pah=(1/3)*(Ht+Lt*math.tan(beta_rad))*Pah
    Md_u2_Weau=1.2*Weau*dWeau
    Md_u2_peau=(He/3)*Peau
    Md_u2_Q =dQ*Q
    Md_u2_P=dP*P
    Md_u2_Wq1=-1.35*d4*Wq1
    Md_u2_Wp1=-1.35*d4*Wp1
    Md_u2_Wq=-1.35*d3*Wq
    Md_u2_Wp=-1.35*d3*Wp
    Md_u2_Q_av=-dpph*Q_av
    Md_u2_P_av=-dpph*P_av
    Mstb_u2= abs(Md_u2_1+ Md_u2_2+ Md_u2_3+ Md_u2_4+ Md_u2_5+ Md_u2_6+ Md_u2_7+Md_u2_8+Md_u2_pph+Md_u2_pav+Md_u2_Weau+ Md_u2_Wq1+  Md_u2_Wp1+Md_u2_Wq+ Md_u2_Wp)
    Mdstb_u2=abs(Md_u2_pah+Md_u2_peau+ Md_u2_Q+Md_u2_P+Md_u2_Q_av+Md_u2_P_av)

    #ELS toutes combinaisons
    Md_s_1= -d1*W1
    Md_s_2=-d2*W2
    Md_s_3=-d3*W3
    Md_s_4= -d4*W4
    Md_s_5=-d5*W5
    Md_s_6=-d6*W6
    Md_s_7=-d7*W7
    Md_s_8=-d8*W8
    Md_s_pph=-(Hsv/3)*Pp
    Md_s_pav=-Ls*Pav
    Md_s_pah=(1/3)*(Ht+Lt*math.tan(beta_rad))*Pah
    Md_s_Weau=Weau*dWeau
    Md_s_peau=(He/3)*Peau
    Md_s_Q =dQ*Q
    Md_s_P=dP*P
    Md_s_Wq1=-d4*Wq1
    Md_s_Wp1=-d4*Wp1
    Md_s_Wq=-d3*Wq
    Md_s_Wp=-d3*Wp
    Md_s_Q_av=-dpph*Q_av
    Md_s_P_av=-dpph*P_av
    Mstb_s= abs(Md_s_1+ Md_s_2+ Md_s_3+ Md_s_4+ Md_s_5+ Md_s_6+ Md_s_7+Md_s_8+Md_s_pph+Md_s_pav+Md_s_Weau+ Md_s_Wq1+  Md_s_Wp1+Md_s_Wq+ Md_s_Wp)
    Mdstb_s=Md_s_pah+Md_s_peau+ Md_s_Q+Md_s_P+Md_s_Q_av+Md_s_P_av

    moments_renversement={
        'Mstb_u1':round(Mstb_u1),
        'Mdstb_u1':round(Mdstb_u1),
        'Mstb_u2':round(Mstb_u2),
        'Mdstb_u2':round(Mdstb_u2),
        'Mstb_s':round(Mstb_s),
        'Mdstb_s':round(Mdstb_s),
    }
    resultat_renv = verification_renversement(moments_renversement)
    #Moment par rapport au point O
    Mx1= x1*W1
    Mx2=x2*W2
    Mx3=x3*W3
    Mx4=x4*W4
    Mx5=x5*W5
    Mx6=x6*W6
    Mx7=x7*W7
    Mx8=x8*W8
    Mxpah=xpah*Pah
    Mxpav=-xpav*Pav
    MxWeau=-Weau*xWeau
    Mxpeau=(He/3)*Peau
    Mxpph=-(Hsv/3)*Pp
    MxQ =xQ*Q
    MxP=xP*P
    MxWq1=x4*Wq1
    MxWp1=x4*Wp1
    MxWq=x3*Wq
    MxWp=x3*Wp
    MxQ_av=xpph*Q_av
    MxP_av=xpph*P_av
    
    #vérification au glissement : elle s'éffectue à l'ELU avec la combinaison Qmin qui 
    # minimise les actions stabilisatrices et maximise les actions destabilisatrices
    
    Vd_gl_u2=W1+W2+W3+W4+W5+W6+W7+W8+1.2*Weau+Pav+Wq1+Wp1+Wp
    Hd_gl_u2=1.35*Pah+1.2*Peau-P_av+1.35*P+1.35*Q
    
    resultat_gl2=Calcul_Rpd_Rhd(Er,Eo,Hd_gl_u2,Vd_gl_u2,phi_f,Cu_f,gamma_sol,CDD,CDR,PCB,Kp,Ls,Hsv)
    
    Vd_gl_u1=1.35*(W1+W2+W3+W4+W5+W6+W7+W8)+1.2*Weau+1.35*(Pav+Wq1+Wp1+Wp)
    Hd_gl_u1=Pah+1.2*Peau-P_av+P+Q
    
    resultat_gl1=Calcul_Rpd_Rhd(Er,Eo,Hd_gl_u1,Vd_gl_u1,phi_f,Cu_f,gamma_sol,CDD,CDR,PCB,Kp,Ls,Hsv)
    
    #limite de l'excentrement :Elle s'éffectue a l'ELU avec les 
    # combinaisons Qmax,Qmin et aussi à l'ELS avec les combinaisons Qmax et Qmin
    Vd_u_max=1.35*(W1+W2+W3+W4+W5+W6+W7+W8)+1.2*Weau+1.35*(Pav+Wq1+Wp1+Wp)
    Vd_u_min=W1+W2+W3+W4+W5+W6+W7+W8+1.2*Weau+Pav+Wq1+Wp1+Wp
    Md_u_max=abs(1.35*(Mx1+Mx2+Mx3+Mx4+Mx5+Mx6+Mx7+Mx8+Mxpah+Mxpav+Mxpph+MxQ+MxP+MxWp+MxWp1+MxWq+MxWq1+MxP_av+MxQ_av)+1.2*(MxWeau+Mxpeau))
    Md_u_min=abs(Mx1+Mx2+Mx3+Mx4+Mx5+Mx6+Mx7+Mx8+Mxpah+Mxpav+Mxpph+MxQ+MxP+MxWp+MxWp1+MxWq+MxWq1+MxP_av+MxQ_av+1.2*(MxWeau+Mxpeau))
    Hd_u_max = Pah+Peau-P_av+P+Q
    Hd_u_min = 1.35*Pah+1.2*Peau-P_av+1.35*P+1.35*Q
    
    Vd_s=W1+W2+W3+W4+W5+W6+W7+W8+Weau+Pav+Wq1+Wp1+Wp
    Md_s=abs(Mx1+Mx2+Mx3+Mx4+Mx5+Mx6+Mx7+Mx8+Mxpah+Mxpav+Mxpph+MxQ+MxP+MxWp+MxWp1+MxWq+MxWq1+MxP_av+MxQ_av+MxWeau+Mxpeau)
    resultat_le=Limite_excentrement(Md_u_max,Md_u_min,Md_s,Vd_u_max,Vd_u_min,Vd_s,Ls)
    # Vérification au poinçonnement 
    Hd_cp_u1=1.35*Pah+1.2*Peau-P_av+1.35*P+1.35*Q
    Hd_cp_u2=Hd_cp_u1
    Hd_s=Pah+Peau-P_av+P+Q
    resultat_cp=Calcul_capacite_portante_SF(Md_u_max,Md_u_min,Md_s,Vd_u_max,Vd_u_min,Vd_s,Hd_cp_u1,Hd_cp_u2,Hd_s,Ls,Hsv,phi,gamma_sol,Cu,d,beta_i,a1,b1,c1,Kpo,Kp_max,pl1,pl2,pl3,pl4,pl5,pl6,pl7,pl8,pl9,pl10,pl11,pl12,pl13,pl14,pl15,pl16)
    #Calcul de tassement
    resutat_tassement=Calcul_tassement_semelle_filante(L,Ls,Hsv,Md_s,Vd_s,gamma_sol,alpha,E1,E2,E3,E4,E5,E6,E7,E8,E9,E10,E11,E12,E13,E14,E15,E16)
    #Moment en A pour dimmentionnement de la fondation
    MA_u=abs(1.35*(Md1+Md2+Md3+Md4+Md5+Md6+Md7+Md8+Mdpah+Mdpav+Mdpph+MdWp+MdWp1+MdP_av+MdWeau+Mdpeau)+1.5*(MdWq+MdWq1+MdQ_av))
    MA_s=abs(Md1+Md2+Md3+Md4+Md5+Md6+Md7+Md8+Mdpah+Mdpav+Mdpph+MdWp+MdWp1+MdP_av+MdWeau+Mdpeau+MdWq+MdWq1+MdQ_av)
    Vd_u=1.35*(W1+W2+W3+W4+W5+W6+W7+W8+Weau+Pav)+1.35*(Wq1+Wp1+Wp)
    Vd_s=W1+W2+W3+W4+W5+W6+W7+W8+Weau+Pav+Wq1+Wp1+Wp
    efforts_patin={
        'MA_u':round(MA_u,2),
        'MA_s':round(MA_s,2),
        'Vd_u':round(Vd_u,2),
        'Vd_s':round(Vd_s,2)
    }

    return {
        'resultat_gl1':resultat_gl1,
        'resultat_gl2':resultat_gl2,
        'resultat_le':resultat_le,
        'resultat_cp':resultat_cp,
        'res_tassement': resutat_tassement,
        'resultat_renv':resultat_renv,
        'efforts_patin':efforts_patin,
        'moments_renversement':moments_renversement,
        'Ka': round(Ka, 4),
        'Kp': round(Kp, 4),
        'W1':round(W1,2),
        'W2':round(W2,2),
        'W3':round(W3,2),
        'W4':round(W4,2),
        'W5':round(W5,2),
        'W6':round(W6,2),
        'W7':round(W7,2),
        'W8':round(W8,2),
        'Weau':round(Weau,2),
        'Peau':round(Peau,2),
        'Pah':round(Pah,2),
        'Pav':round(Pav,2),
        'Pph':round(Pp,2),
        'Wp': round(Wp,2),
        'Wq': round(Wq,2),
        'Wp1': round(Wp1,2),
        'Wq1': round(Wq1,2),
        'Pp2': round(P,2),
        'Pq2': round(Q,2),
        'Md1':round(Md1,2),
        'Md2':round(Md2,2),
        'Md3':round(Md3,2),
        'Md4':round(Md4,2),
        'Md5':round(Md5,2),
        'Md6':round(Md6,2),
        'Md7':round(Md7,2),
        'Md8':round(Md8,2),
        'Mdpph':round(Mdpph,2),  
        'Mdpav':round(Mdpav,2),  
        'Mdpah':round(Mdpah,2), 
        'Mdpeau':round(Mdpeau,2), 
        'MdQ':round(MdQ,2),
        'MdP':round(MdP,2),
        'MdWp1':round(MdWp1,2),
        'MdWq1':round(MdWq1,2),
        'MdWp':round(MdWp,2),
        'MdWq':round(MdWq,2),
        'MdQ_av':round(MdQ_av,2),
        'MdP_av':round(MdP_av,2),
        'Mx1':round(Mx1,2),
        'Mx2':round(Mx2,2),
        'Mx3':round(Mx3,2),
        'Mx4':round(Mx4,2),
        'Mx5':round(Mx5,2),
        'Mx6':round(Mx6,2),
        'Mx7':round(Mx7,2),
        'Mx8':round(Mx8,2),
        'Mxpph':round(Mxpph,2),  
        'Mxpav':round(Mxpav,2),  
        'Mxpah':round(Mxpah,2), 
        'Mxpeau':round(Mxpeau,2),
        'MxPq2':round(MxQ,2),
        'MxPp2':round(MxP,2),
        'MxWp1':round(MxWp1,2),
        'MxWq1':round(MxWq1,2),
        'MxWp':round(MxWp,2),
        'MxWq':round(MxWq,2),
        'MxQ_av':round(MxQ_av,2),
        'MxP_av':round(MxP_av,2),
        'lamda':round(lamda_rad,3),
        'x1':abs(round(x1,2)), 
        'x2':abs(round(x2,2)), 
        'x3':abs(round(x3,2)), 
        'x4':abs(round(x4,2)),  
        'x5':abs(round(x5,2)), 
        'x6':abs(round(x6,2)), 
        'x7':abs(round(x7,2)), 
        'x8':abs(round(x8,2)), 
        'xpah':abs(round(xpah,2)), 
        'xpav':abs(round(xpav,2)), 
        'xWeau':abs(round(xWeau,2)), 
        'xpeau':abs(round(xpeau,2)), 
        'xpph':abs(round(xpph,2)), 
        'xPq2':abs(round(xQ,2)), 
        'xPp2':abs(round(xP,2)), 
        'xWq1':abs(round(xWq1,2)), 
        'xWp1':abs(round(xWp1,2)), 
        'xWq':abs(round(xWq,2)), 
        'xWp':abs(round(xWp,2)), 
        'd1':abs(round(d1,2)), 
        'd2':abs(round(d2,2)), 
        'd3':abs(round(d3,2)), 
        'd4':abs(round(d4,2)),  
        'd5':abs(round(d5,2)), 
        'd6':abs(round(d6,2)), 
        'd7':abs(round(d7,2)), 
        'd8':abs(round(d8,2)), 
        'dpah':abs(round(dpah,2)), 
        'dpav':abs(round(dpav,2)), 
        'dWeau':abs(round(dWeau,2)), 
        'dpeau':abs(round(dpeau,2)), 
        'dpph':abs(round(dpph,2)), 
        'dPq2':abs(round(dQ,2)), 
        'dPp2':abs(round(dP,2)), 
        'dWq1':abs(round(dWq1,2)), 
        'dWp1':abs(round(dWp1,2)), 
        'dWq':abs(round(dWq,2)), 
        'dWp':abs(round(dWp,2)), 
        'Vd_gl_u2':round(Vd_gl_u2,2),
        'Hd_gl_u2':round(Hd_gl_u2,2),
        'Vd_gl_u1':round(Vd_gl_u1,2),
        'Hd_gl_u1':round(Hd_gl_u1,2),
        'Vd_le_u1': round(Vd_u_max,2),
        'Hd_le_u1': round(Hd_u_max,2),
        'Vd_le_u2': round(Vd_u_min,2),
        'Hd_le_u2': round(Hd_u_min,2),
        'Md_le_u1': round(Md_u_max,2),
        'Md_le_u2': round(Md_u_min,2),
        'Vd_le_s': round(Vd_s,2),
        'Hd_le_s': round(Hd_s,2),
        'Md_le_s': round(Md_s,2), 
        'Vd_cp_u1': round(Vd_u_max,2), 
        'Hd_cp_u1': round(Hd_cp_u1,2),
        'Vd_cp_u2': round(Vd_u_min,2),
        'Hd_cp_u2': round(Hd_cp_u2,2),
        'Md_cp_u1': round(Md_u_max,2),
        'Md_cp_u2': round(Md_u_min,2),
        'Vd_cp_s': round(Vd_s,2),
        'Hd_cp_s': round(Hd_s,2),
        'Md_cp_s': round(Md_s,2), 
        'Vd_tassement_s': round(Vd_s,2)
    }


def bilan_effort_mur_t_contrefort(Ec,dc,L,Ht,Hsv,He,Ls,Lt,Eo,Es,beta,phi,Cu,phi_f,Cu_f,gamma_sol,q1,p1,q2,p2,p,q,dph,CDD,CDR,PCB,d,beta_i,a1,b1,c1,Kpo,Kp_max,alpha,pl1,pl2,pl3,pl4,pl5,pl6,pl7,pl8,pl9,pl10,pl11,pl12,pl13,pl14,pl15,pl16,E1,E2,E3,E4,E5,E6,E7,E8,E9,E10,E11,E12,E13,E14,E15,E16):
    """Cette fonction calcule et renvois tout les éfforts agissant 
    sur le mur en T avec contrefort ainsi que tout les moments associés
    NB: Le calcul est fait pour une bande de largeur da=distance axiale entre les contreforts 
    avec un contrefort au centre
 
    Args:
        Ht(réel):Hauteur du mur(m)
        Hsv(réel):Hauteur du sol en aval(m)
        He(réel):Hauteur de la nappe d'eau(m)
        Ls(réel):Largeur de la semelle(m)
        Eo(réel):Epaisseur du voile(m)
        Es(réel):Epaisseur de la semelle(m)
        Ec(réel):Epaisseur des contreforts(m)
        dc(réel):Distance entre les contreforts
        Lt(réel):Largeur du talon(m)
        beta(réel):inclinaison du terrain(°)
        gamma_sol(réel):poids volumique du sol de remblai(KN/m3)
        phi(réel):Angle de frottement interne du sol de remblai(°)
        delta(réel): Angle de frotement mur_sol(°)
        q1(réel):Surchage d'exploitation en amont du mur(KN/m²)
        q2(réel):Surchage d'exploitation éventuele à une distance dph du mur(KN/m²)
        p2(réel):Surchage permanente en amont du mur(KN/m²)
        p2(réel):Surchage permanente éventuele à une distance dph du mur(KN/m²)
        p(réel):Surchage permanente en aval du mur(KN/m²)
        q(réel):Surchage d'exploitation en aval du mur (KN/m²)
        L(réel):Longeueur totale du mur(m)  
        """
    Er=Eo
    b=0
    if CDR=="Coulé en place":
        delta=phi
    else:
        delta=2*phi/3
    beta_rad = math.radians(beta)
    delta_rad = math.radians(delta)
    phi_rad = math.radians(phi)
    da=dc+Ec
    gamma_b=25
    gamma_eau=10
    Hv=Ht-Es
    Lp=Ls-(Lt+Eo)
    W1=Hv*Eo*da*gamma_b
    W3=Lt*Es*da*gamma_b
    W4=Er*Es*gamma_b
    W5=Lp*Es*da*gamma_b
    W7= ((1/2)*(Hv+Hv+Lt*math.tan(beta_rad))*Lt*da-(1/2)*Hv*Lt*Ec)*gamma_sol+(1/2)*Lt*Hv*Ec*gamma_b 
    W6=Lp*(Hsv-Es)*da*gamma_sol 
    #poids du contrefort
   
    # lamda_rad = math.radians(lamda)
    #inclinaison des ations de poussée sur l'écran fictif
    
    y = math.asin((math.sin(beta_rad))/math.sin(phi_rad))
    teta= 45+phi/2+(y-beta)/2
    teta_rad=math.radians(teta)
    
    if Hv <= Lt*math.tan(teta_rad):
        delta_sol=beta
        delta_surch=max(beta,phi/3)
    else:
        delta_o=max(beta,(2/3)*phi)
        delta_sol= beta +(delta_o-beta)*(1-(Lt*math.tan(teta_rad))/Hv)**2
        delta_surch=delta_sol
    
    delta_sol_rad = math.radians(delta_sol)
    lamda_rad=0
    na=math.sin(phi_rad+delta_rad)*math.sin(phi_rad-beta_rad)
    da=math.cos(delta_rad+lamda_rad)*math.cos(beta_rad-lamda_rad)
    np=math.sin(phi_rad+delta_rad)*math.sin(phi_rad+beta_rad)
    dp=math.cos(delta_rad-lamda_rad)*math.cos(beta_rad-lamda_rad)
    Ka=((math.cos(phi_rad-lamda_rad))**2)/(((math.cos(lamda_rad))**2)*(math.cos(delta_rad+lamda_rad))*(1+math.sqrt(na/da))**2)
    Kp=((math.cos(phi_rad+lamda_rad))**2)/(((math.cos(lamda_rad))**2)*(math.cos(delta_rad  -lamda_rad))*(1+math.sqrt(np/dp))**2)
    
    Weau=Lt*1*gamma_eau*He    #poids de l'eau sur talon
    Peau=(1/2)*(gamma_eau)*(He)**2  #poussée de l'eau 
    Pa=(1/2)*Ka*gamma_sol*(Ht+Lt*math.tan(beta_rad))**2#Force de poussée
    Pah=Pa*math.cos(delta_sol_rad)
    Pav=Pa*math.sin(delta_sol_rad)
    Pp=Kp*gamma_sol*((Hsv)/2)**2 #Force de butée
    #Poussées du aux surcharges amont 
    if dph*math.tan(phi_rad)> Hv:            #Poussées du aux surcharges
        Q=Ka*q1*(Ht+Lt*math.tan(beta_rad))
        P=Ka*p1*(Ht+Lt*math.tan(beta_rad))
    else :
        Q=Ka*(q1+q2)*(Ht+Lt*math.tan(beta_rad))
        P=Ka*(p1+p2)*(Ht+Lt*math.tan(beta_rad))
    #Surcharge sur bloc monolitique sur talon
    Wq1=q1*Lt
    Wp1=p1*Lt
    #Poussées du aux surcharges aval
    Q_av=Kp*q*Hsv
    P_av=Kp*p*Hsv
    #Surcharge sur bloc monolitique sur patin
    Wq=q*Lp
    Wp=p*Lp
    #Bras de levier Pour le calcul des moment au point A
    d1= Lp + Eo/2
    d3=Ls-Lt/2
    d4= Lp+Er/2
    d5=Lp/2
    d6=Lp/2
    d7=Ls-Lt/2
    dpah=(1/3)*(Ht+Lt*math.tan(beta_rad))
    dpav=Ls
    dWeau=Ls-Lt/2
    dpeau=He/3
    dpph=Hsv/3
    dQ=(1/2)*(Ht+Lt*math.tan(beta_rad))
    dP=(1/2)*(Ht+Lt*math.tan(beta_rad))
    dWq1=d4
    dWp1=d4
    dWq=d3
    dWp=d3
    dQ_av=dpph
    dP_av=dpph
    
     #Bras de levier Pour le calcul des moment au point O
    x1= (Ls/2)-d1
    x3=(Ls/2)-d3
    x4=Ls/2-d4
    x5=Ls/2-d5
    x6=Ls/2-d6
    x7=Ls/2-d7
    xpah=(1/3)*(Ht+Lt*math.tan(beta_rad))
    xpav=Ls/2
    xWeau=Ls/2-dWeau
    xpeau=He/3
    xpph=Hsv/3
    xQ=(1/2)*(Ht+Lt*math.tan(beta_rad))
    xP=(1/2)*(Ht+Lt*math.tan(beta_rad))
    xWq1=x4
    xWp1=x4
    xWq=x3
    xWp=x3
    xQ_av=xpph
    xP_av=xpph
    #Moments par rapport au point A
    
    Md1= -(Lp + Eo/2)*W1
    Md3=-d3*W3
    Md4= -d4*W4
    Md5=-d5*W5
    Md6=-d6*W6
    Md7=-d7*W7
    Mdpph=-(Hsv/3)*Pp
    Mdpav=-Ls*Pav
    Mdpah=(1/3)*(Ht+Lt*math.tan(beta_rad))*Pah
    MdWeau=Weau*dWeau
    Mdpeau=(He/3)*Peau
    MdQ =dQ*Q
    MdP=dP*P
    MdWq1=-d4*Wq1
    MdWp1=-d4*Wp1
    MdWq=-d3*Wq
    MdWp=-d3*Wp
    MdQ_av=-dpph*Q_av
    MdP_av=-dpph*P_av
    
    #Moment par rapport au point O
    Mx1= (Lp + Eo/2)*W1
    Mx3=x3*W3
    Mx4= x4*W4
    Mx5=x5*W5
    Mx6=x6*W6
    Mx7=x7*W7
    Mxpah=(1/3)*(Ht+Lt*math.tan(beta_rad))*Pah
    Mxpav=-(Ls/2)*Pav
    MxWeau=Weau*xWeau
    Mxpeau=(He/3)*Peau
    Mxpph=-(Hsv/3)*Pp
    MxQ =xQ*Q
    MxP=xP*P
    MxWq1=x4*Wq1
    MxWp1=x4*Wp1
    MxWq=x3*Wq
    MxWp=x3*Wp
    MxQ_av=xpph*Q_av
    MxP_av=xpph*P_av
    
    #vérification au glissement : elle s'éffectue à l'ELU avec la combinaison Qmin qui 
    # minimise les actions stabilisatrices et maximise les actions destabilisatrices
    
    Vd_gl_u2=W1+W7+W3+W4+W5+W6+1.2*Weau+Pav+Wq1+Wp1+Wp
    Hd_gl_u2=1.35*Pah+1.2*Peau-P_av+1.35*P+1.35*Q
    
    resultat_gl2=Calcul_Rpd_Rhd(Eo,Eo,Hd_gl_u2,Vd_gl_u2,phi_f,Cu_f,gamma_sol,CDD,CDR,PCB,Kp,Ls,Hsv)
    
    Vd_gl_u1=1.35*(W1+W7+W3+W4+W5+W6)+1.2*Weau+1.35*(Pav+Wq1+Wp1+Wp)
    Hd_gl_u1=Pah+1.2*Peau-P_av+P+Q
    
    resultat_gl1=Calcul_Rpd_Rhd(Eo,Eo,Hd_gl_u1,Vd_gl_u1,phi_f,Cu_f,gamma_sol,CDD,CDR,PCB,Kp,Ls,Hsv)
    
    #limite de l'excentrement :Elle s'éffectue a l'ELU avec les 
    # combinaisons Qmax,Qmin et aussi à l'ELS avec les combinaisons Qmax et Qmin
    Vd_u_max = 1.35*(W1+W7+W3+W4+W5+W6)+1.2*Weau+1.35*(Pav+Wq1+Wp1+Wp)
    Hd_u_max = Pah+Peau-P_av+P+Q
    Vd_u_min = W1+W7+W3+W4+W5+W6+1.2*Weau+Pav+Wq1+Wp1+Wp
    Hd_u_min = 1.35*Pah+1.2*Peau-P_av+1.35*P+1.35*Q
    
    Md_u_max = abs(1.35*(Mx1+Mx7+Mx3+Mx4+Mx5+Mx6+Mxpah+Mxpav+Mxpph+MxQ+MxP+MxWp+MxWp1+MxWq+MxWq1+MxP_av+MxQ_av)+1.2*(MxWeau+Mxpeau))
    Md_u_min = abs(Mx1+Mx7+Mx3+Mx4+Mx5+Mx6+Mxpah+Mxpav+Mxpph+MxQ+MxP+MxWp+MxWp1+MxWq+MxWq1+MxP_av+MxQ_av+1.2*(MxWeau+Mxpeau))
    
    Vd_s = W1+W7+W3+W4+W5+W6+Weau+Pav+Wq1+Wp1+Wp
    Hd_s = Pah+Peau-P_av+P+Q
    Md_s =  abs(Mx1+Mx7+Mx3+Mx4+Mx5+Mx6+Mxpah+Mxpav+Mxpph+MxQ+MxP+MxWp+MxWp1+MxWq+MxWq1+MxP_av+MxQ_av+MxWeau+Mxpeau)
    resultat_le = Limite_excentrement(Md_u_max,Md_u_min,Md_s,Vd_u_max,Vd_u_min,Vd_s,Ls)
    # Vérification au poinçonnement 
    Hd_cp_u1 = 1.35*Pah+1.2*Peau-P_av+1.35*P+1.35*Q
    Hd_cp_u2 = Hd_cp_u1
    Hd_s = Pah+Peau-P_av+P+Q
    resultat_cp = Calcul_capacite_portante_SF(Md_u_max,Md_u_min,Md_s,Vd_u_max,Vd_u_min,Vd_s,Hd_cp_u1,Hd_cp_u2,Hd_s,Ls,Hsv,phi,gamma_sol,Cu,d,beta_i,a1,b1,c1,Kpo,Kp_max,pl1,pl2,pl3,pl4,pl5,pl6,pl7,pl8,pl9,pl10,pl11,pl12,pl13,pl14,pl15,pl16)
    #Calcul de tassement
    resutat_tassement = Calcul_tassement_semelle_filante(L,Ls,Hsv,Md_s,Vd_s,gamma_sol,alpha,E1,E2,E3,E4,E5,E6,E7,E8,E9,E10,E11,E12,E13,E14,E15,E16)
    
    #Moment en A pour dimmentionnement de la fondation
    MA_u=abs(1.35*(Md1+Md7+Md3+Md4+Md5+Md6+Mdpah+Mdpav+Mdpph+MdWp+MdWp1+MdP_av+MdWeau+Mdpeau)+1.5*(MdWq+MdWq1+MdQ_av))
    MA_s=abs(Md1+Md7+Md3+Md4+Md5+Md6+Mdpah+Mdpav+Mdpph+MdWp+MdWp1+MdP_av+MdWeau+Mdpeau+MdWq+MdWq1+MdQ_av)
    Vd_u=1.35*(W1+W7+W3+W4+W5+W6+Weau+Pav)+1.35*(Wq1+Wp1+Wp)
    Vd_s=W1+W7+W3+W4+W5+W6+Weau+Pav+Wq1+Wp1+Wp
    efforts_patin={
        'MA_u':round(MA_u,2),
        'MA_s':round(MA_s,2),
        'Vd_u':round(Vd_u,2),
        'Vd_s':round(Vd_s,2)
    }
    
     #Verification renversement
       # ELU1
   
    Md_u1_1= -d1*W1
    Md_u1_3=-d3*W3
    Md_u1_4=-d4*W4
    Md_u1_5=-d5*W5
    Md_u1_6=-d6*W6
    Md_u1_7= -d7*W7
    Md_u1_pph=-1.35*(Hsv/3)*Pp
    Md_u1_pav=-1.35*Ls*Pav
    Md_u1_pah=(1/3)*(Ht+Lt*math.tan(beta_rad))*Pah
    Md_u1_Weau=-Weau*dWeau
    Md_u1_peau=1.2*(He/3)*Peau
    Md_u1_Q =1.35*dQ*Q
    Md_u1_P=1.35*dP*P
    Md_u1_Wq1=-d4*Wq1
    Md_u1_Wp1=-d4*Wp1
    Md_u1_Wq=-d3*Wq
    Md_u1_Wp=-d3*Wp
    Md_u1_Q_av=-1.35*dpph*Q_av
    Md_u1_P_av=-1.35*dpph*P_av
    
    Mstb_u1= abs(Md_u1_1+ Md_u1_3+ Md_u1_4+ Md_u1_5+ Md_u1_6+ Md_u1_7+ Md_u1_7+Md_u1_pph+Md_u1_pav+Md_u1_Weau+ Md_u1_Wq1+  Md_u1_Wp1+Md_u1_Wq+ Md_u1_Wp)
    Mdstb_u1=abs(Md_u1_pah+Md_u1_peau+ Md_u1_Q+Md_u1_P+Md_u1_Q_av+Md_u1_P_av)
        
    # ELU2
    Md_u2_1= -1.35*d1*W1
    Md_u2_3=-1.35*d3*W3
    Md_u2_4= -1.35*d4*W4
    Md_u2_5=-1.35*d5*W5
    Md_u2_6=-1.35*d6*W6
    Md_u2_7=-1.35*d7*W7
    Md_u2_pph=-(Hsv/3)*Pp
    Md_u2_pav=-Ls*Pav
    Md_u2_pah=(1/3)*(Ht+Lt*math.tan(beta_rad))*Pah
    Md_u2_Weau=1.2*Weau*dWeau
    Md_u2_peau=(He/3)*Peau
    Md_u2_Q =dQ*Q
    Md_u2_P=dP*P
    Md_u2_Wq1=-1.35*d4*Wq1
    Md_u2_Wp1=-1.35*d4*Wp1
    Md_u2_Wq=-1.35*d3*Wq
    Md_u2_Wp=-1.35*d3*Wp
    Md_u2_Q_av=-dpph*Q_av
    Md_u2_P_av=-dpph*P_av
    Mstb_u2 = abs(Md_u2_1+ Md_u2_3+ Md_u2_4+ Md_u2_5+ Md_u2_6+ Md_u2_7+Md_u2_pph+Md_u2_pav+Md_u2_Weau+ Md_u2_Wq1+  Md_u2_Wp1+Md_u2_Wq+ Md_u2_Wp)
    Mdstb_u2 = abs(Md_u2_pah+Md_u2_peau+ Md_u2_Q+Md_u2_P+Md_u2_Q_av+Md_u2_P_av)

    #ELS toutes combinaisons
    Md_s_1= -d1*W1
    Md_s_3=-d3*W3
    Md_s_4= -d4*W4
    Md_s_5=-d5*W5
    Md_s_6=-d6*W6
    Md_s_7=-d7*W7
    Md_s_pph=-(Hsv/3)*Pp
    Md_s_pav=-Ls*Pav
    Md_s_pah=(1/3)*(Ht+Lt*math.tan(beta_rad))*Pah
    Md_s_Weau=Weau*dWeau
    Md_s_peau=(He/3)*Peau
    Md_s_Q =dQ*Q
    Md_s_P=dP*P
    Md_s_Wq1=-d4*Wq1
    Md_s_Wp1=-d4*Wp1
    Md_s_Wq=-d3*Wq
    Md_s_Wp=-d3*Wp
    Md_s_Q_av=-dpph*Q_av
    Md_s_P_av=-dpph*P_av
    Mstb_s= abs(Md_s_1+ Md_s_3+ Md_s_4+ Md_s_5+ Md_s_6+ Md_s_7+Md_s_pph+Md_s_pav+Md_s_Weau+ Md_s_Wq1+  Md_s_Wp1+Md_s_Wq+ Md_s_Wp)
    Mdstb_s=Md_s_pah+Md_s_peau+ Md_s_Q+Md_s_P+Md_s_Q_av+Md_s_P_av

    moments_renversement={
        'Mstb_u1':round(Mstb_u1),
        'Mdstb_u1':round(Mdstb_u1),
        'Mstb_u2':round(Mstb_u2),
        'Mdstb_u2':round(Mdstb_u2),
        'Mstb_s':round(Mstb_s),
        'Mdstb_s':round(Mdstb_s),
    }
    resultat_renv = verification_renversement(moments_renversement)
    return {
        'resultat_gl1':resultat_gl1,
        'resultat_gl2':resultat_gl2,
        'resultat_le':resultat_le,
        'resultat_cp':resultat_cp,
        'res_tassement': resutat_tassement,
        'resultat_renv':resultat_renv,
        'efforts_patin':efforts_patin,
        'moments_renversement':moments_renversement,
        'Ka': round(Ka, 4),
        'Kp': round(Kp, 4),
        'W1':round(W1,2),
        'W7':round(W7,2),
        'W3':round(W3,2),
        'W4':round(W4,2),
        'W5':round(W5,2),
        'W6':round(W6,2),
        'Wp': round(Wp,2),
        'Wq': round(Wq,2),
        'Wp1': round(Wp1,2),
        'Wq1': round(Wq1,2),
        'Peau':round(Peau,2),
        'Weau':round(Weau,2),
        'Pah':round(Pah,2),
        'Pav':round(Pav,2),
        'Pp':round(Pp,2),
        'Md1':round(Md1,2),
        'Md7':round(Md7,2),
        'Md3':round(Md3,2),
        'Md4':round(Md4,2),
        'Md5':round(Md5,2),
        'Md6':round(Md6,2),
        'Pp2': round(P,2),
        'Pq2': round(Q,2),
        'Mdpph':round(Mdpph,2),  
        'Mdpav':round(Mdpav,2),  
        'Mdpah':round(Mdpah,2), 
        'Mdpeau':round(Mdpeau,2),
        'MdPq2':round(MdQ,2),
        'MdPq2':round(MdP,2),
        'MdWp1':round(MdWp1,2),
        'MdWq1':round(MdWq1,2),
        'MdWp':round(MdWp,2),
        'MdWq':round(MdWq,2),
        'MdQ_av':round(MdQ_av,2),
        'MdP_av':round(MdP_av,2), 
        'Mx1':round(Mx1,2),
        'Mx7':round(Mx7,2),
        'Mx3':round(Mx3,2),
        'Mx4':round(Mx4,2),
        'Mx5':round(Mx5,2),
        'Mx6':round(Mx6,2),
        'Mxpph':round(Mxpph,2),  
        'Mxpav':round(Mxpav,2),  
        'Mxpah':round(Mxpah,2), 
        'Mxpeau':round(Mxpeau,2),
        'MxPq2':round(MxQ,2),
        'MxPp2':round(MxP,2),
        'MxWp1':round(MxWp1,2),
        'MxWq1':round(MxWq1,2),
        'MxWp':round(MxWp,2),
        'MxWq':round(MxWq,2),
        'MxQ_av':round(MxQ_av,2),
        'MxP_av':round(MxP_av,2),
        'delta':delta,
        'x1':abs(round(x1,2)), 
        'x3':abs(round(x3,2)), 
        'x4':abs(round(x4,2)),  
        'x5':abs(round(x5,2)), 
        'x6':abs(round(x6,2)), 
        'x7':abs(round(x7,2)), 
        'xpah':abs(round(xpah,2)), 
        'xpav':abs(round(xpav,2)), 
        'xWeau':abs(round(xWeau,2)), 
        'xpeau':abs(round(xpeau,2)), 
        'xpph':abs(round(xpph,2)), 
        'xPq2':abs(round(xQ,2)), 
        'xPp2':abs(round(xP,2)), 
        'xWq1':abs(round(xWq1,2)), 
        'xWp1':abs(round(xWp1,2)), 
        'xWq':abs(round(xWq,2)), 
        'xWp':abs(round(xWp,2)), 
        'd1':abs(round(d1,2)), 
        'd3':abs(round(d3,2)), 
        'd4':abs(round(d4,2)),  
        'd5':abs(round(d5,2)), 
        'd6':abs(round(d6,2)), 
        'd7':abs(round(d7,2)), 
        'dpah':abs(round(dpah,2)), 
        'dpav':abs(round(dpav,2)), 
        'dWeau':abs(round(dWeau,2)), 
        'dpeau':abs(round(dpeau,2)), 
        'dpph':abs(round(dpph,2)), 
        'dPq2':abs(round(dQ,2)), 
        'dPp2':abs(round(dP,2)), 
        'dWq1':abs(round(dWq1,2)), 
        'dWp1':abs(round(dWp1,2)), 
        'dWq':abs(round(dWq,2)), 
        'dWp':abs(round(dWp,2)),
        'Vd_gl_u2':round(Vd_gl_u2,2),
        'Hd_gl_u2':round(Hd_gl_u2,2),
        'Vd_gl_u1':round(Vd_gl_u1,2),
        'Hd_gl_u1':round(Hd_gl_u1,2),
        'Vd_le_u1': round(Vd_u_max,2),
        'Hd_le_u1': round(Hd_u_max,2),
        'Vd_le_u2': round(Vd_u_min,2),
        'Hd_le_u2': round(Hd_u_min,2),
        'Md_le_u1': round(Md_u_max,2),
        'Md_le_u2': round(Md_u_min,2),
        'Vd_le_s': round(Vd_s,2),
        'Hd_le_s': round(Hd_s,2),
        'Md_le_s': round(Md_s,2), 
        'Vd_cp_u1': round(Vd_u_max,2), 
        'Hd_cp_u1': round(Hd_cp_u1,2),
        'Vd_cp_u2': round(Vd_u_min,2),
        'Hd_cp_u2': round(Hd_cp_u2,2),
        'Md_cp_u1': round(Md_u_max,2),
        'Md_cp_u2': round(Md_u_min,2),
        'Vd_cp_s': round(Vd_s,2),
        'Hd_cp_s': round(Hd_s,2),
        'Md_cp_s': round(Md_s,2), 
        'Vd_tassement_s': round(Vd_s,2),
    }
        