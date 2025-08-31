import math
def Verification_sismique(Kp,Ple,Ht,Hsv,He,Ls,Lt,Eo,Es,Er,beta,phi,phi_f,Cu_k,gamma_sol,q1,p1,q2,p2,p,q,dph,CDR,S,agr,gamma_I,r,a_s,b_s,c,d,e,f,m1,K,K_prime,Ct,Cm,C_prime_M,beta_sis,gamma_sis,gamma_Rd,PCB=1):
        
     """Cette fonction calcule, renvoi les valeurs de Rpd,Rhd et indique si la condition de non glissement
     est vérifiée
    Args:
        Ple(réel):Préssion limite équivalente(KN/m²) 
        Kp(réel):Facteur de portance
        CDD(carractère):Indique la situation de projet selon que nous soyons en conditions drainnées ou non drainée
        CDR(carractère):Indique si le mur est préfabriqué(P) ou coulé sur place (CEP)
        Cu_k(réel)!:Valeur carractéristique de la cohésion drainnée
        Ls(réel): Largeur de la semelle(m)
        phi_f(réel): Angle de frottement critique du sol de fondation
        delta(réel): Angle de frottement Mur_sol
        gamma_sol(réel):Poids volumique du sol de remblais
        D(réel):Profondeur d'ancrage de la semelle
        a,b,c,d,e,f,m,K,K_prime,Ct,Cm,C_prime_M,beta_sis,gamma_sis(réels):Paramètres numériques dépendant du type de sol pour la détermination de la capacité portante sismique
        Kp(réel):facteur de portance 
        ple(réel):Préssion limite équivalente(MPa)
        S(réel): paramètre carracytéristique de la classe de sol
        agr(réel) :Accélération de reférence du sol dépendament de la zone d'implantation de l'ouvrage
        r(réel):Facteur lié à la mobilité du mur
        gamma_I(réel):coéfficient d'importance
        Ht(réel):Hauteur du mur(m)
        Hsv(réel):Hauteur du sol en aval(m)
        He(réel):Hauteur de la nappe d'eau(m)
        Ls(réel):Largeur de la semelle(m)
        Eo(réel):Epaisseur sup du voile(m)
        Er(réel):Epaisseur inf du voile(m)
        Es(réel):Epaisseur de la semelle(m)
        Lt(réel):Largeur du talon(m)
        beta(réel):inclinaison du terrain(°)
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
     
     gamma_phi_pr=1.25  #Facteur partiel sur l'angle de frottement
     phi_pr_d_rad= math.atan((math.tan(phi_rad))/gamma_phi_pr)
     teta_rad_a=math.atan((Kh)/(1+Kv_a))
     teta_rad_d=math.atan((Kh)/(1+Kv_d))
     delta_d_rad= math.atan((math.tan(delta_rad))/gamma_phi_pr)
     if Er==Eo:
         psi_rad=math.pi/2
     else:
         psi_rad=math.atan(Hv/(Er-Eo))
         
     if beta_rad<=phi_pr_d_rad-teta_rad_a:
         z1=math.sin(phi_pr_d_rad+delta_d_rad)*math.sin(phi_pr_d_rad-beta_rad-teta_rad_a)
         z2=math.sin(psi_rad-teta_rad_a-delta_d_rad)*math.sin(psi_rad+beta_rad)
         z3=math.cos(teta_rad_a)*((math.sin(psi_rad))**2)*(math.sin(psi_rad-teta_rad_a-delta_d_rad))
         z4=(1+math.sqrt(z1/z2))**2   
         z5=(math.sin(psi_rad+phi_pr_d_rad-teta_rad_a))**2
         K_a=(z5)/(z3*z4)
     else:
        z3=math.cos(teta_rad_a)*((math.sin(psi_rad))**2)*(math.sin(psi_rad-teta_rad_a-delta_d_rad))
        z5=(math.sin(psi_rad+phi_pr_d_rad-teta_rad_a))**2
        K_a=z5/z3
          
     if beta_rad<=phi_pr_d_rad-teta_rad_d:
         z1=math.sin(phi_pr_d_rad+delta_d_rad)*math.sin(phi_pr_d_rad-beta_rad-teta_rad_d)
         z2=math.sin(psi_rad-teta_rad_d-delta_d_rad)*math.sin(psi_rad+beta_rad)
         z3=math.cos(teta_rad_d)*((math.sin(psi_rad))**2)*(math.sin(psi_rad-teta_rad_d-delta_d_rad))
         z4=(1+math.sqrt(z1/z2))**2   
         z5=(math.sin(psi_rad+phi_pr_d_rad-teta_rad_d))**2
         K_d=(z5)/(z3*z4)
     else:
         z3=math.cos(teta_rad_d)*((math.sin(psi_rad))**2)*(math.sin(psi_rad-teta_rad_d-delta_d_rad))
         z5=(math.sin(psi_rad+phi_pr_d_rad-teta_rad_d))**2
         K_d=z5/z3
     
      #Détermination de la poussée dynamique globale
      
     y=math.asin((math.sin(beta_rad))/math.sin(phi_rad))
     teta= 45+phi/2+(y-beta)/2
     teta_rad=math.radians(teta)
     if Hv <= Lt*math.tan(teta_rad):
        delta_sol=beta
        delta_surch=max(beta,phi_pr_d_rad/3)
     else:
        delta_o=max(beta,(2/3)*phi_pr_d_rad)
        delta_sol= beta +(delta_o-beta)*(1-(Lt*math.tan(teta_rad))/Hv)**2
        delta_surch=delta_sol 
     delta_sol_rad = math.radians(delta_sol)
     gamma_etoile=gamma_sol
     Ews=(1/2)*gamma_eau*He**2
     Ewd=(7/12)*Kh*gamma_eau*He**2
     Ed_a=(1/2)*gamma_etoile*(1+Kv_a)*K_a*(Ht+Lt*math.tan(beta_rad))**2 +Ews+Ewd
     Ed_d=(1/2)*gamma_etoile*(1+Kv_d)*K_d*(Ht+Lt*math.tan(beta_rad))**2 +Ews+Ewd
     na=math.sin(phi_pr_d_rad+delta_d_rad)*math.sin(phi_pr_d_rad-beta_rad)
     da=math.cos(delta_d_rad+lamda_rad)*math.cos(beta_rad-lamda_rad)
     np=math.sin(phi_pr_d_rad+delta_d_rad)*math.sin(phi_pr_d_rad+beta_rad)
     dp=math.cos(delta_d_rad-lamda_rad)*math.cos(beta_rad-lamda_rad)
     ka=((math.cos(phi_pr_d_rad-lamda_rad))**2)/(((math.cos(lamda_rad))**2)*(math.cos(delta_d_rad+lamda_rad))*(1+math.sqrt(na/da))**2)
     kp=((math.cos(phi_pr_d_rad+lamda_rad))**2)/(((math.cos(lamda_rad))**2)*(math.cos(delta_d_rad  -lamda_rad))*(1+math.sqrt(np/dp))**2)
    
     Pa=(1/2)*ka*gamma_sol*(Ht+Lt*math.tan(beta_rad))**2   #Force de poussée
     #Incrément dynamique de poussée
     Fa_sta=Pa
     Fa_dyn_d=Ed_d-Fa_sta
     Fa_dyn_a=Ed_a-Fa_sta
     #Synthèse des éfforts de poussée à prendre en compte
     Fa_sta_h=Pa*math.cos(delta_sol_rad)
     Fa_sta_v=Pa*math.sin(delta_sol_rad)
     Fa_dyn_d_h=Pa*math.cos(delta_sol_rad)
     Fa_dyn_d_v=Pa*math.cos(delta_sol_rad)
     Fa_dyn_a_v=Pa*math.sin(delta_sol_rad)
     Fa_dyn_a_h=Pa*math.sin(delta_sol_rad)
     
     xFa_sta_h=(1/3)*(Ht+(Lt+b)*math.tan(beta_rad))
     xFa_sta_v=Lt/2
     dFa_sta_h=(1/3)*(Ht+(Lt+b)*math.tan(beta_rad))
     dFa_sta_v=Lt
     xFa_dyn_d_h= dFa_dyn_d_h= (1/2)*(Ht+(Lt+b)*math.tan(beta_rad))
     xFa_dyn_a_h=dFa_dyn_a_h= (1/2)*(Ht+(Lt+b)*math.tan(beta_rad))
     xFa_dyn_a_v=Lt/2
     xFa_dyn_d_v=Lt/2
     dFa_dyn_a_v=Lt
     dFa_dyn_d_v=Lt
     
     MxFa_sta_h=xFa_sta_h*Fa_sta_h
     MxFa_sta_v=-xFa_sta_v* Fa_sta_v
     MxFa_dyn_d_h=xFa_dyn_d_h*Fa_dyn_d_h
     MxFa_dyn_a_h=xFa_dyn_d_h*Fa_dyn_a_h
     MxFa_dyn_d_v=xFa_dyn_d_v*Fa_dyn_d_v
     MxFa_dyn_a_v=xFa_dyn_a_v*Fa_dyn_a_v
     MdFa_sta_h=dFa_sta_h*Fa_sta_h
     MdFa_sta_v=-dFa_sta_v* Fa_sta_v
     MdFa_dyn_d_h=dFa_dyn_d_h*Fa_dyn_d_h
     MdFa_dyn_a_h=dFa_dyn_d_h*Fa_dyn_a_h
     MdFa_dyn_d_v=dFa_dyn_d_v*Fa_dyn_d_v
     MdFa_dyn_a_v=dFa_dyn_a_v*Fa_dyn_a_v
     
     if dph*math.tan(phi_rad)> Hv:            #Poussées du aux surcharges
        Q=ka*q1*(Ht+Lt*math.tan(beta_rad))
        P=ka*p1*(Ht+Lt*math.tan(beta_rad))
     else :
        Q=ka*(q1+q2)*(Ht+Lt*math.tan(beta_rad))
        P=ka*(p1+p2)*(Ht+Lt*math.tan(beta_rad))
    
     FhQ=Kh*Q
     FvQ_a=Kv_a*Q
     FvQ_d=Kv_d*Q
     FhP=Kh*P
     FvP_a=Kv_a*P
     FvP_d=Kv_d*P
     
     xQ=(1/2)*(Ht+Lt*math.tan(beta_rad))
     xP=(1/2)*(Ht+Lt*math.tan(beta_rad))
     xFvQ_a=xFvQ_d=Lt/2
     xFvP_a=xFvP_d=Lt/2
     dQ=(1/2)*(Ht+Lt*math.tan(beta_rad))
     dP=(1/2)*(Ht+Lt*math.tan(beta_rad))
     dFvQ_a=dFvQ_d=Lt
     dFvP_a=dFvP_d=Lt
     
     MxQ =xQ*Q
     MxP=xP*P
     MxFvQ_a=-xFvQ_a*FvQ_a
     MxFvQ_d=-xFvQ_d*FvQ_d
     MxFhQ=xQ*FhQ
     MxFvP_a=-xFvP_a*FvP_a
     MxFvP_d=-xFvP_d*FvP_d
     MxFhP=xP*FhP
     MdQ =dQ*Q
     MdP=dP*P
     MdFvQ_a=-dFvQ_a*FvQ_a
     MdFvQ_d=-dFvQ_d*FvQ_d
     MdFhQ=dQ*FhQ
     MdFvP_a=-dFvP_a*FvP_a
     MdFvP_d=-dFvP_d*FvP_d
     MdFhP=dP*FhP
     
     #Calcul des forces d'inertie sismiques
     W1=Hv*Eo*gamma_b
     Fh1=Kh*W1
     Fv1_a=W1*Kv_a
     Fv1_d=W1*Kv_d
     x1=Ls/2-(Lp + Eo/2)  
     xFh1=dFh1=Ht/2
     Mx1= x1*W1
     MxFv1_a= Fv1_a*x1
     MxFv1_d= Fv1_d*x1
     MxFh1=xFh1*Fh1
     dFh1=Ht/2
     d1=-(Lp + Eo/2)
     Md1=d1*W1
     MdFv1_a= Fv1_a*d1
     MdFv1_d= Fv1_d*d1
     MdFh1=dFh1*Fh1
     
     W2=(1/2)*b*Hv*gamma_b
     Fh2=Kh*W2
     Fv2_a=W2*Kv_a
     Fv2_d=W2*Kv_d
     x2=(Ls/2)-(Lp+Eo+b/3)
     xFh2=Es+Hv/3
     Mx2=x2*W2
     MxFv2_a= Fv2_a*x2
     MxFv2_d= Fv2_d*x2
     MxFh2=xFh2*Fh2
     dFh2=Ht/2
     d2=-(Lp+Eo+b/3)
     Md2=d2*W2
     MdFv2_a= Fv2_a*d2
     MdFv2_d= Fv2_d*d2
     MdFh2=dFh2*Fh2
     
     W3=Lt*Es*gamma_b
     Fh3=Kh*W3
     Fv3_a=W3*Kv_a
     Fv3_d=W3*Kv_d
     x3=Ls/2-(Ls-Lt/2)
     xFh3=Es/2
     Mx3=x3*W3
     MxFv3_a= Fv3_a*x3
     MxFv3_d= Fv3_d*x3
     MxFh3=xFh3*Fh3
     dFh3=Ht/2
     d3=-(Ls-Lt/2)
     Md3=d3*W3
     MdFv3_a= Fv3_a*d3
     MdFv3_d= Fv3_d*d3
     MdFh3=dFh3*Fh3
     
     W4=Er*Es*gamma_b
     Fh4=Kh*W4
     Fv4_a=W4*Kv_a
     Fv4_d=W4*Kv_d
     x4=Ls/2-(Lp+Er/2)
     xFh4=Es/2
     Mx4=x4*W4
     MxFv4_a= Fv4_a*x4
     MxFv4_d= Fv4_d*x4
     MxFh4=xFh4*Fh4
     dFh4=Ht/2
     d4=-(Lp+Er/2)
     Md4=d4*W4
     MdFv4_a= Fv4_a*d4
     MdFv4_d= Fv4_d*d4
     MdFh4=dFh4*Fh4
    
     
     W5=Lp*Es*gamma_b
     Fh5=Kh*W5
     Fv5_a=W5*Kv_a
     Fv5_d=W5*Kv_d
     x5=Ls/2-Lp/2
     xFh5=Es/2
     Mx5=x5*W5
     MxFv5_a= Fv5_a*x5
     MxFv5_d= Fv5_d*x5
     MxFh5=xFh5*Fh5
     dFh5=Ht/2
     d5=-Lp/2
     Md5=d5*W5
     MdFv5_a= Fv5_a*d5
     MdFv5_d= Fv5_d*d5
     MdFh5=dFh5*Fh5
     
     W6=Lp*(Hsv-Es)*gamma_sol
     Fh6=Kh*W6
     Fv6_a=W6*Kv_a
     Fv6_d=W6*Kv_d
     x6=Ls/2-(Lp/2)
     xFh6=Es+(1/2)*(Hsv-Es)
     Mx6=x6*W6
     MxFv6_a= Fv6_a*x6
     MxFv6_d= Fv6_d*x6
     MxFh6=xFh6*Fh6
     dFh6=Ht/2
     d6=-Lp/2
     Md6=d6*W6
     MdFv6_a= Fv6_a*d6
     MdFv6_d= Fv6_d*d6
     MdFh6=dFh6*Fh6
     
     W7= (Lt/2)*(Hv+b*math.tan(beta_rad)+Hv+(Lt+b)*math.tan(beta_rad))*gamma_sol
     Fh7=Kh*W7
     Fv7_a=W7*Kv_a
     Fv7_d=W7*Kv_d
     x7=Ls/2-(Ls-Lt/2)
     xFh7=(1/2)*(Ht+(Lt+b)*math.tan(beta_rad))
     Mx7=x7*W7
     MxFv7_a= Fv7_a*x7
     MxFv7_d= Fv7_d*x7
     MxFh7=xFh7*Fh7
     dFh7=Ht/2
     d7=-(Ls-Lt/2)
     Md7=d7*W7
     MdFv7_a= Fv7_a*d7
     MdFv7_d= Fv7_d*d7
     MdFh7=dFh7*Fh7
     
     W8=(Hv+b*math.tan(beta_rad))*(b/2)*gamma_sol
     Fh8=Kh*W8
     Fv8_a=W8*Kv_a
     Fv8_d=W8*Kv_d
     x8=Ls/2-(Lp+Er-b/3)
     xFh8=Es+2*Hv/3
     Mx8=x8*W8
     MxFv8_a= Fv8_a*x8
     MxFv8_d= Fv8_d*x8
     MxFh8=xFh8*Fh8
     dFh8=Ht/2
     d8=-(Lp+Er-b/3)
     Md8=d8*W8
     MdFv8_a= Fv8_a*d8
     MdFv8_d= Fv8_d*d8
     MdFh8=dFh8*Fh8
       
     if dph<Lt+b:
       Wq1=(q1)*(Lt+b)+q2*(Lt+b-dph)
       Wp1=p1*(Lt+b)+p2*(Lt+b-dph)
     else:
         Wq1=(q1)*(Lt+b)
         Wp1=p1*(Lt+b)
     Fhq1=Kh*Wq1
     Fvq1_a=Kv_a*Wq1
     Fvq1_d=Kv_d*Wq1
     xq1=x3
     xFhq1=Ht
     Mxq1=xq1*Wq1
     MFvq1_a= Fvq1_a*xq1
     MFvq1_d= Fvq1_d*xq1
     MxFhq1=xFhq1*Fhq1
     Fhp1=Kh*Wp1
     Fvp1_a=Kv_a*Wp1
     Fvp1_d=Kv_d*Wp1
     xp1=x3
     xFhp1=Ht
     Mxp1=xp1*Wp1
     MFvp1_a= Fvp1_a*xp1
     MFvp1_d= Fvp1_d*xp1
     MxFhp1=xFhp1*Fhp1
     dq1=d3
     dFhq1=Ht
     Mdq1=dq1*Wq1
     MFvq1_a= Fvq1_a*dq1
     MFvq1_d= Fvq1_d*dq1
     MdFhq1=dFhq1*Fhq1
     Fhp1=Kh*Wp1
     Fvp1_a=Kv_a*Wp1
     Fvp1_d=Kv_d*Wp1
     dp1=d3
     dFhp1=Ht
     Mdp1=dp1*Wp1
     MFvp1_a= Fvp1_a*dp1
     MFvp1_d= Fvp1_d*dp1
     MdFhp1=dFhp1*Fhp1
     
     #Surcharge sur bloc monolitique sur patin
     if PCB:
         Wq=q*Lp
         Wp=p*Lp
     else:
        Wq=0
        Wp=0
        
     Fhq=Kh*Wq
     Fvq_a=Kv_a*Wq
     Fvq_d=Kv_d*Wq
     xq=x5
     xFhq=Hsv
     Mxq=xq*Wq
     MxFvq_a= Fvq_a*xq
     MxFvq_d= Fvq_d*xq
     MxFhq=xFhq*Fhq
     Fhp=Kh*Wp
     Fvp_a=Kv_a*Wp
     Fvp_d=Kv_d*Wp
     xp=x5
     xFhp=Hsv
     Mxp=xp*Wp
     MFvp_a= Fvp_a*xp
     MFvp_d= Fvp_d*xp
     MxFhp=xFhp*Fhp
     dq=d5
     dFhq=Hsv
     Mdq=dq*Wq
     MdFvq_a= Fvq_a*dq
     MdFvq_d= Fvq_d*dq
     MdFhq=dFhq*Fhq
     Fhp=Kh*Wp
     Fvp_a=Kv_a*Wp
     Fvp_d=Kv_d*Wp
     dp=d5
     dFhp=Hsv
     Mdp=dp*Wp
     MFvp_a= Fvp_a*dp
     MFvp_d= Fvp_d*dp
     MdFhp=dFhp*Fhp
     
     N_ED_a=W1+W2+W3+W4+W5+W6+W7+W8+Fa_sta_v+ Fa_dyn_a_v+ FvP_a+ Fv1_a+Fv2_a+ Fv3_a+ Fv4_a+ Fv5_a+ Fv6_a+ Fv7_a+ Fv8_a- Fvp_a+ Fvp1_a+Wp+Wp1+0.3*( FvQ_a+Fvq1_a+Fvq_a+Wq+Wq1)
     N_ED_d=W1+W2+W3+W4+W5+W6+W7+W8+Fa_sta_v+ Fa_dyn_d_v+ FvP_d+ Fv1_d+Fv2_d+ Fv3_d+ Fv4_d+ Fv5_d+ Fv6_d+ Fv7_d+ Fv8_d- Fvp_d+ Fvp1_d+Wp+Wp1+0.3*( FvQ_d+Fvq1_d+Fvq_d+Wq+Wq1)
     V_ED_a=Fa_sta_h+ Fa_dyn_a_h+ FhP+ Fh1+Fh2+ Fh3+ Fh4+ Fh5+ Fh6+ Fh7+ Fh8- Fhp+ Fhp1+0.3*( FhQ+Fhq1+Fhq)
     V_ED_d=Fa_sta_h+ Fa_dyn_d_h+ FhP+ Fh1+Fh2+ Fh3+ Fh4+ Fh5+ Fh6+ Fh7+ Fh8- Fhp+ Fhp1+0.3*( FhQ+Fhq1+Fhq)
     M_ED_a=MxFa_sta_h-MxFa_sta_v+ MxFa_dyn_a_h-MxFa_dyn_a_v+Mx1-MxFv1_a+MxFh1+Mx2-MxFv2_a+MxFh2+Mx3-MxFv3_a+MxFh3+Mx4-MxFv4_a+MxFh4+Mx5-MxFv5_a+MxFh5+Mx6-MxFv6_a+MxFh6+Mx7-MxFv7_a+MxFh7+Mx8-MxFv8_a+MxFh8+MxP+MxFhP+MxFvP_a+0.3*( MxQ+MxFvQ_a+MxFhQ)
     M_ED_d=MxFa_sta_h-MxFa_sta_v+ MxFa_dyn_d_h-MxFa_dyn_d_v+Mx1-MxFv1_d+MxFh1+Mx2-MxFv2_d+MxFh2+Mx3-MxFv3_d+MxFh3+Mx4-MxFv4_d+MxFh4+Mx5-MxFv5_d+MxFh5+Mx6-MxFv6_d+MxFh6+Mx7-MxFv7_d+MxFh7+Mx8-MxFv8_d+MxFh8+MxP+MxFhP+MxFvP_a+0.3*( MxQ+MxFvQ_a+MxFhQ)
     
     B=Ls 
     D=Hsv
     #Justification
     N_bar_a=gamma_Rd*N_ED_a/N_max
     N_bar_d=gamma_Rd*N_ED_d/N_max
     
     V_bar_a=gamma_Rd*V_ED_a/N_max
     V_bar_d=gamma_Rd*V_ED_d/N_max
     
     M_bar_a=(gamma_Rd*M_ED_a)/(N_max*B)
     M_bar_d=(gamma_Rd*M_ED_d)/(N_max*B)
     
     if Cu_k!=0:
        F_bar=gamma_sol*ag*ST*S*B/Cu_k
     else:
        F_bar=ag/(g*math.tan(phi_pr_d_rad))
        #Vérification capacité portante sismique
        
        #Pour un séisme ascendend   
     y1=((1-e*F_bar)**Ct)*((beta_sis*V_bar_a))**Ct
     y2=((N_bar_a)**a_s)*((1-m1*(F_bar**K))**K_prime - N_bar_a)**b_s
     y3=((1-f*F_bar)**(C_prime_M))*(gamma_sis*M_bar_a)**Cm
     y4=((N_bar_a)**(c))*((1-m1*(F_bar)**(K))**(K_prime)-N_bar_a)**d
     print(N_bar_a,F_bar)
     print(y2)
     res_VS_asc = (y1/y2)+(y3/y4)
     if (y1/y2)+(y3/y4)-1<=0:
         VCP_Sis_a=True
     else:  
        VCP_Sis_a=False   
           #Pour un séisme descendend   
     y1=((1-e*F_bar)**Ct)*((beta_sis*V_bar_a))**Ct
     y2=((N_bar_d)**a_s)*((1-m1*(F_bar)**(K))**(K_prime)-N_bar_d)**b_s
     y3=((1-f*F_bar)**(C_prime_M))*(gamma_sis*M_bar_d)**Cm
     y4=((N_bar_d)**(c))*((1-m1*(F_bar)**(K))**(K_prime)-N_bar_d)**d
     res_VS_desc = (y1/y2)+(y3/y4)
     
     if (y1/y2)+(y3/y4)-1<=0:
         VCP_Sis_d=True
     else:  
        VCP_Sis_d=False  
      
      
      #Glissement sismique
     if CDR=="Coulé en place":
        delta=math.radians(phi_f)
     else:
        delta=2*math.radians(phi_f)/3
      #Pour un séisme ascendent
     z1=math.sin(math.radians(phi_f))*math.sin(math.radians(phi_f)+beta_rad-teta_rad_a)
     z2=math.sin(psi_rad-beta_rad)*math.sin(psi_rad-teta_rad_a)
     z3=math.cos(teta_rad_a)*((math.sin(psi_rad))**2)*(math.sin(psi_rad+teta_rad_a))
     z4=(1-math.sqrt(z1/z2))**2   
     z5=(math.sin(psi_rad+math.radians(phi_f)-teta_rad_a))**2
      
      
     K_a_g=z5/(z3*z4)
     F_Rd_a=N_ED_a*math.tan(delta)/gamma_phi_pr
     
     E_pd_a=min((0.3/2)*gamma_etoile*(1+Kv_a)*K_a*D**2,(1/2)*gamma_etoile*D**2)
     
     if V_ED_a<=F_Rd_a+E_pd_a:
        VNG_sis_a=True
     else:
        VNG_sis_a=False
      #Pour un séisme descendent
     z1=math.sin(math.radians(phi_f))*math.sin(math.radians(phi_f)+beta_rad-teta_rad_d)
     z2=math.sin(psi_rad-beta_rad)*math.sin(psi_rad-teta_rad_d)
     z3=math.cos(teta_rad_d)*((math.sin(psi_rad))**2)*(math.sin(psi_rad+teta_rad_d))
     z4=(1-math.sqrt(z1/z2))**2   
     z5=(math.sin(psi_rad+math.radians(phi_f)-teta_rad_d))**2
      
      
     K_d_g=z5/(z3*z4)
     F_Rd_d=N_ED_d*math.tan(delta)/gamma_phi_pr
     
     E_pd_d=min((0.3/2)*gamma_etoile*(1+Kv_d)*K_d*D**2,(1/2)*gamma_etoile*D**2)
     
     if V_ED_d<=F_Rd_d+E_pd_d:
        VNG_sis_d=True
     else:
        VNG_sis_d=False
      #Moments pour le dimensionnement des fondations
     M_EDd_a=MdFa_sta_h-MdFa_sta_v+ MdFa_dyn_a_h-MdFa_dyn_a_v+Md1-MdFv1_a+MdFh1+Md2-MdFv2_a+MdFh2+Md3-MdFv3_a+MdFh3+Md4-MdFv4_a+MdFh4+Md5-MdFv5_a+MdFh5+Md6-MdFv6_a+MdFh6+Md7-MdFv7_a+MdFh7+Md8-MdFv8_a+MdFh8+MdP+MdFhP+MdFvP_a+0.3*( MdQ+MdFvQ_a+MdFhQ)
     M_EDd_d=MdFa_sta_h-MdFa_sta_v+ MdFa_dyn_d_h-MdFa_dyn_d_v+Md1-MdFv1_d+MdFh1+Md2-MdFv2_d+MdFh2+Md3-MdFv3_d+MdFh3+Md4-MdFv4_d+MdFh4+Md5-MdFv5_d+MdFh5+Md6-MdFv6_d+MdFh6+Md7-MdFv7_d+MdFh7+Md8-MdFv8_d+MdFh8+MdP+MdFhP+MdFvP_a+0.3*( MdQ+MdFvQ_a+MdFhQ)
      
     MA_u_a=abs(1.35*(MdFa_sta_h-MdFa_sta_v+ MdFa_dyn_a_h-MdFa_dyn_a_v+Md1-MdFv1_a+MdFh1+Md2-MdFv2_a+MdFh2+Md3-MdFv3_a+MdFh3+Md4-MdFv4_a+MdFh4+Md5-MdFv5_a+MdFh5+Md6-MdFv6_a+MdFh6+Md7-MdFv7_a+MdFh7+Md8-MdFv8_a+MdFh8+MdP+MdFhP+MdFvP_a)+1.5*(MdQ+MdFvQ_a+MdFhQ))
     MA_u_d=abs(1.35*(MdFa_sta_h-MdFa_sta_v+ MdFa_dyn_d_h-MdFa_dyn_d_v+Md1-MdFv1_d+MdFh1+Md2-MdFv2_d+MdFh2+Md3-MdFv3_d+MdFh3+Md4-MdFv4_d+MdFh4+Md5-MdFv5_d+MdFh5+Md6-MdFv6_d+MdFh6+Md7-MdFv7_d+MdFh7+Md8-MdFv8_d+MdFh8+MdP+MdFhP+MdFvP_d)+1.5*(MdQ+MdFvQ_d+MdFhQ))
     MA_u=max(MA_u_a,MA_u_d)
     MA_s_a=abs(MdFa_sta_h-MdFa_sta_v+ MdFa_dyn_a_h-MdFa_dyn_a_v+Md1-MdFv1_a+MdFh1+Md2-MdFv2_a+MdFh2+Md3-MdFv3_a+MdFh3+Md4-MdFv4_a+MdFh4+Md5-MdFv5_a+MdFh5+Md6-MdFv6_a+MdFh6+Md7-MdFv7_a+MdFh7+Md8-MdFv8_a+MdFh8+MdP+MdFhP+MdFvP_a)+MdQ+MdFvQ_a+MdFhQ
     MA_s_d=abs(MdFa_sta_h-MdFa_sta_v+ MdFa_dyn_d_h-MdFa_dyn_d_v+Md1-MdFv1_d+MdFh1+Md2-MdFv2_d+MdFh2+Md3-MdFv3_d+MdFh3+Md4-MdFv4_d+MdFh4+Md5-MdFv5_d+MdFh5+Md6-MdFv6_d+MdFh6+Md7-MdFv7_d+MdFh7+Md8-MdFv8_d+MdFh8+MdP+MdFhP+MdFvP_d)+MdQ+MdFvQ_d+MdFhQ
     MA_s=max(MA_u_a,MA_u_d)
     Vu_N_ED_a=1.35*(W1+W2+W3+W4+W5+W6+W7+W8+Fa_sta_v+ Fa_dyn_a_v+ FvP_a+ Fv1_a+Fv2_a+ Fv3_a+ Fv4_a+ Fv5_a+ Fv6_a+ Fv7_a+ Fv8_a- Fvp_a+ Fvp1_a+Wp+Wp1)+1.5*( FvQ_a+Fvq1_a+Fvq_a+Wq+Wq1)
     Vu_N_ED_d=1.35*(W1+W2+W3+W4+W5+W6+W7+W8+Fa_sta_v+ Fa_dyn_d_v+ FvP_d+ Fv1_d+Fv2_d+ Fv3_d+ Fv4_d+ Fv5_d+ Fv6_d+ Fv7_d+ Fv8_d- Fvp_d+ Fvp1_d+Wp+Wp1)+1.5*( FvQ_d+Fvq1_d+Fvq_d+Wq+Wq1)
     Vd_u=max(Vu_N_ED_a,Vu_N_ED_d)
     Vs_N_ED_a=W1+W2+W3+W4+W5+W6+W7+W8+Fa_sta_v+ Fa_dyn_a_v+ FvP_a+ Fv1_a+Fv2_a+ Fv3_a+ Fv4_a+ Fv5_a+ Fv6_a+ Fv7_a+ Fv8_a- Fvp_a+ Fvp1_a+Wp+Wp1+ FvQ_a+Fvq1_a+Fvq_a+Wq+Wq1
     Vs_N_ED_d=W1+W2+W3+W4+W5+W6+W7+W8+Fa_sta_v+ Fa_dyn_d_v+ FvP_d+ Fv1_d+Fv2_d+ Fv3_d+ Fv4_d+ Fv5_d+ Fv6_d+ Fv7_d+ Fv8_d- Fvp_d+ Fvp1_d+Wp+Wp1+ FvQ_d+Fvq1_d+Fvq_d+Wq+Wq1
     Vd_s=max(Vs_N_ED_a,Vs_N_ED_d)
     resultat_patin={
        'MA_u':round(MA_u,2),
        'MA_s':round(MA_s,2),
        'Vd_u':round(Vd_u,2),
        'Vd_s':round(Vd_s,2)
     }
     return{
        'res_VS_desc':round(res_VS_desc,3),
        'res_VS_asc':round(res_VS_asc,3),
        'Kh':round(Kh,3),
        'Kv-':round(Kv_a,3),
        'Kv+':round(Kv_d,3),
         'K-':round(K_a,3),
         'K+':round(K_d,3),
         'Ed-':round(Ed_a,2),
         'Ed+':round(Ed_d,2),
         'Pa':round(Pa,2),
         'Fa_stath':round(Fa_sta_h,2),
         'Fa_statv':round(Fa_sta_v,2),
         'Fa_dyn_h-':round(Fa_dyn_a_h),
         'Fa_dyn_h+':round(Fa_dyn_d_h),
         'Fa_dyn_v-':round(Fa_dyn_a_v),
         'Fa_dyn_v+':round(Fa_dyn_d_v),
         'W1':round(W1,2),
         'Fh1':round(Fh1,2),
         'Fv1-':round(Fv1_a,2),
         'Fv1+':round(Fv1_d,2),
         'W2':round(W2,2),
         'Fh2':round(Fh2,2),
         'Fv2-':round(Fv2_a,2),
         'Fv2+':round(Fv2_d,2),
         'W3':round(W3,2),
         'Fh3':round(Fh3,2),
         'Fv3-':round(Fv3_a,2),
         'Fv3+':round(Fv3_d,2),
         'W4':round(W4,2),
         'Fh4':round(Fh4,2),
         'Fv4-':round(Fv4_a,2),
         'Fv4+':round(Fv4_d,2),
         'W5':round(W5,2),
         'Fh5':round(Fh5,2),
         'Fv5-':round(Fv5_a,2),
         'Fv5+':round(Fv5_d,2),
         'W6':round(W6,2),
         'Fh6':round(Fh6,2),
         'Fv6-':round(Fv6_a,2),
         'Fv6+':round(Fv6_d,2),
         'W7':round(W7,2),
         'Fh7':round(Fh7,2),
         'Fv7-':round(Fv7_a,2),
         'Fv7+':round(Fv7_d,2),
         'W8':round(W8,2),
         'Fh8':round(Fh8,2),
         'Fv8-':round(Fv8_a,2),
         'Fv8+':round(Fv8_d,2),
         'N_ED-':round(N_ED_a,2),
         'N_ED+':round(N_ED_d,2),
         'V_ED-':round(V_ED_a,2),
         'V_ED+':round(V_ED_d,2),
         'M_ED-':round(N_ED_a,2),
         'M_ED+':round(N_ED_d,2),
         'N_max':round(N_max,2),
         'N_bar-':round(N_bar_a,2),
         'N_bar+':round(N_bar_d,2),
         'V_bar-':round(V_bar_a,2),
         'V_bar+':round(N_bar_d,2),
         'M_bar-':round(M_bar_a,2),
         'M_bar+':round(M_bar_d,2),
         'F_bar':round(F_bar,3),
         'VCP_sis-':VCP_Sis_a,
         'VCP_sis+':VCP_Sis_d,
         'Kg+':round(K_a_g,2),
         'Kg-':round(K_d_g,2),
         'F_Rd-':round(F_Rd_a,2),
         'F_Rd+':round(F_Rd_d,2),
         'Epd-':round(E_pd_a),
         'Epd+':round(E_pd_d),
         'VNG_sis-':VNG_sis_a,
         'VNG_sis+':VNG_sis_d,
         'ka':round(ka,3)
          
      }  
# resultats=Verification_sismique(Kp=1,Ple=2.872,Ht=4,Hsv=1,He=0,Ls=6.3,Lt=4.1,Eo=0.6,Es=0.5,Er=0.6,beta=18.4,phi=25,phi_f=35,Cu_k=0,gamma_sol=19,q1=0,p1=0,q2=0,p2=0,p=0,q=0,\
#                                  dph=2,CDR="Coulé en place",S=1.8,agr=0.7,gamma_I=1,r=2,a_s=0.92,b_s=1.25,c=0.92,d=1.25,e=0.41,f=0.32,m1=0.96,K=1,K_prime=0.39,Ct=1.14,Cm=1.01,C_prime_M=1.01,beta_sis=2.90,gamma_sis=2.80,gamma_Rd=1.15)
 
# resultats2=Verification_sismique(Kp=1,Ple=2.872,Ht=3,Hsv=1,He=1,Ls=6.3,Lt=4.1,Eo=0.2,Es=0.5,Er=0.6,beta=18.4,phi=30,phi_f=35,Cu_k=0,gamma_sol=19,q1=0,p1=0,q2=0,p2=0,p=0,q=0,\
#                                  dph=2,CDR="Coulé en place",S=1.8,agr=0.7,gamma_I=1,r=2,a_s=0.92,b_s=1.25,c=0.92,d=1.25,e=0.41,f=0.32,m1=0.96,K=1,K_prime=0.39,Ct=1.14,Cm=1.01,C_prime_M=1.01,beta_sis=2.90,gamma_sis=2.80,gamma_Rd=1.15)       
# print("resultats:",resultats)
# print("resultats:",resultats2)
        
        