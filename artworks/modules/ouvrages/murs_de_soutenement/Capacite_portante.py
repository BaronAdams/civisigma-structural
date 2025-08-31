import math
def Calcul_capacite_portante_SF(Md_elu1,Md_elu2,Md_els,Vd_elu1,Vd_elu2,Vd_els,Hd_elu1,Hd_elu2,Hd_els,Ls,D,phi_prime,gamma_sol,c_prime,d,beta_i,a,b,c,Kpo,Kp_max,pl1,pl2,pl3,pl4,pl5,pl6,pl7,pl8,pl9,pl10,pl11,pl12,pl13,pl14,pl15,pl16):
    """Cette fonction calcule, renvoi la valeur de l'excentrement ed et indique si la condition 
    de limitation d'excentrementest vérifié pour les différentes combinaisons
     e
    Args:
        Vd(réel): Valeur de calcul de la résultante verticale selon la combinaison (KN)d(réel):
        d(réel):Valeur de calcul de la résultante horizontale selon la combinaison (KN)
        Md(réel): Valeur de calcul de la résultante des moments par rapport au 
        centre géométrique de la semelle selon la combinaison (KN.m) 
        Ls(réel):Largeur de la semelle(m)
        pl1 à pl16 (réelles): alaes préssions limites de chaque couche en profondeur(Mpa)
        """
    B=Ls
    ed_u1=Md_elu1/Vd_elu1
    ie_u1=1-2*ed_u1/Ls
    ed_u2=Md_elu2/Vd_elu2
    ie_u2=1-2*ed_u2/Ls
    ed_s=Md_els/Vd_els
    ie_s=1-2*ed_s/Ls
   #ed=Md/Vd
    #ie=1-2*ed/B
    ed=max(ed_u1,ed_s,ed_u2)
    if 1-2*ed/B>=0.5:
        hr=1.5*B
    else:
        hr=3*B-6*ed
   
    l1=[pl1,pl2,pl3,pl4,pl5,pl6,pl7,pl8,pl9,pl10,pl11,pl12,pl13,pl14,pl15,pl16]
    l2=l1[0:int(hr)]
    n=0
    p=1
    #if int(hr)>=len(l1):
        #ple_eq=(pl1*pl2*pl3*pl4*pl5*pl6*pl7*pl8*pl9*pl10*pl11*pl12*pl13*pl14*pl15*pl16)**(1/len(l1))
    #else:
    while n<=int(hr)-1:
        p=p*l1[n]
        n+=1
    p=p*(l1[int(hr)])**(hr-int(hr))
    ple_eq=p**(1/hr) #7Présssion limite nette équivalente 
    De=D*pl1/ple_eq    #Profondeur d'encastrement équivalente
    
    #Facteur de portance préssiométrique Kp
    if De/B>2:
        Kp=Kp_max
    else:
        Kp=Kpo+(a+b*(De/B))*(1-math.exp(-c*De/B))
    #Prise en compte de l'inclinaison évantuelle de la charge
    #Vd=min( Vd_els,Vd_elu1,Vd_elu2)
    delta_du1=math.atan(Hd_elu1/Vd_elu1)
    
    phi_prime_rad=math.radians(phi_prime)
    if phi_prime_rad==0 and c_prime>0:
        i_delta_u1=(1-2*delta_du1/math.pi)**2
    elif phi_prime_rad>0 and c_prime==0:
        if delta_du1<math.pi/4:
              i_delta_u1=(1-2*delta_du1/math.pi)**2-(2*delta_du1/math.pi)*(2-3*2*delta_du1/math.pi)*math.exp(-De/B)
        else:
             i_delta_u1=(1-2*delta_du1/math.pi)**2-(1-2*delta_du1/math.pi)*math.exp(-De/B)
    elif c_prime>0 and phi_prime_rad>0:
        if delta_du1<math.pi/4:
              i_delta_u1=(1-2*delta_du1/math.pi)**2-(2*delta_du1/math.pi)*(2-3*2*delta_du1/math.pi)*math.exp(-De/B-(0.6*c_prime)/(gamma_sol*B*math.tan(phi_prime_rad)))
        else:
             i_delta_u1=(1-2*delta_du1/math.pi)**2-(1-2*delta_du1/math.pi)*math.exp(-De/B-(0.6*c_prime)/(gamma_sol*B*math.tan(phi_prime_rad)))
    else:
         i_delta_u1=0        
    
    
    delta_du2=math.atan(Hd_elu2/Vd_elu2)
    
    phi_prime_rad=math.radians(phi_prime)
    if phi_prime_rad==0 and c_prime>0:
        i_delta_u2=(1-2*delta_du2/math.pi)**2
    elif phi_prime_rad>0 and c_prime==0:
        if delta_du2<math.pi/4:
              i_delta_u2=(1-2*delta_du2/math.pi)**2-(2*delta_du2/math.pi)*(2-3*2*delta_du2/math.pi)*math.exp(-De/B)
        else:
             i_delta_u2=(1-2*delta_du2/math.pi)**2-(1-2*delta_du2/math.pi)*math.exp(-De/B)
    elif c_prime>0 and phi_prime_rad>0:
        if delta_du2<math.pi/4:
              i_delta_u2=(1-2*delta_du2/math.pi)**2-(2*delta_du2/math.pi)*(2-3*2*delta_du2/math.pi)*math.exp(-De/B-(0.6*c_prime)/(gamma_sol*B*math.tan(phi_prime_rad)))
        else:
             i_delta_u2=(1-2*delta_du2/math.pi)**2-(1-2*delta_du2/math.pi)*math.exp(-De/B-(0.6*c_prime)/(gamma_sol*B*math.tan(phi_prime_rad)))
    else:
         i_delta_u2=0   
    
    
    delta_ds=math.atan(Hd_els/Vd_els)
    
    phi_prime_rad=math.radians(phi_prime)
    if phi_prime_rad==0 and c_prime>0:
        i_delta_s=(1-2*delta_ds/math.pi)**2
    elif phi_prime_rad>0 and c_prime==0:
        if delta_ds<math.pi/4:
              i_delta_s=(1-2*delta_ds/math.pi)**2-(2*delta_ds/math.pi)*(2-3*2*delta_ds/math.pi)*math.exp(-De/B)
        else:
             i_delta_s=(1-2*delta_ds/math.pi)**2-(1-2*delta_ds/math.pi)*math.exp(-De/B)
    elif c_prime>0 and phi_prime_rad>0:
        if delta_ds<math.pi/4:
              i_delta_s=(1-2*delta_ds/math.pi)**2-(2*delta_ds/math.pi)*(2-3*2*delta_ds/math.pi)*math.exp(-De/B-(0.6*c_prime)/(gamma_sol*B*math.tan(phi_prime_rad)))
        else:
             i_delta_s=(1-2*delta_ds/math.pi)**2-(1-2*delta_ds/math.pi)*math.exp(-De/B-(0.6*c_prime)/(gamma_sol*B*math.tan(phi_prime_rad)))
    else:
         i_delta_s=0     
    #Prise en compte de la présence éventuelle d'un talus à proximité de la semelle
    beta_i_rad=math.radians(beta_i)
    if d>=8*B:
        i_beta=1
    else:
        if phi_prime==0 and c_prime>0 and beta_i_rad<math.pi/4:
            i_beta= 1-(beta_i_rad/math.pi)*(1-(d/(8*B)))**2  
        elif phi_prime>0 and c_prime==0 and beta_i_rad>=math.pi/4 and d+De/math.tan(beta_i_rad): 
            i_beta=1-0.9*(math.tan(beta_i_rad))*(2-math.tan(beta_i_rad))*(1-(d+De/math.tan(beta_i_rad))/(8*B))**2
        elif phi_prime>0 and c_prime>0 :
            j1= 1-0.9*(math.tan(beta_i_rad))*(2-math.tan(beta_i_rad))*(1-(d+De/math.tan(beta_i_rad))/(8*B))**2 
            j2=1-(beta_i_rad/math.pi)*(1-(d/(8*B)))**2 
            i_beta=j1+(j2-j1)*(1-math.exp((-0.6*c_prime)/(gamma_sol*B*math.tan(phi_prime))))
        else:
            i_beta=1
    #Résistance nette du terrain en Mpa
    q_net_u1=Kp*ple_eq*i_beta*i_delta_u1
    q_net_u2=Kp*ple_eq*i_beta*i_delta_u2  
    q_net_s=Kp*ple_eq*i_beta*i_delta_s
    #Conversion en Kpa
    q_net_u1=1000*Kp*ple_eq*i_beta*i_delta_u1
    q_net_u2=1000*Kp*ple_eq*i_beta*i_delta_u2  
    q_net_s=1000*Kp*ple_eq*i_beta*i_delta_s
 
    #Eléments de comparaison
    qo=D*gamma_sol
    A=Ls*1
    Ro=A*qo
    R_vd_u1 = (q_net_u1*A*ie_u1)/(1.4*1.2)
    R_vd_u2 = (q_net_u2*A*ie_u2)/(1.4*1.2)
    R_vd_s = (q_net_s*A*ie_s)/(2.3*1.2)
    if Vd_elu1-Ro<=R_vd_u1:
        VNP_u1=True
    else:
        VNP_u1=False
        
    if Vd_elu2-Ro<=R_vd_u2:
             VNP_u2=True
    else:
        VNP_u2=False
    if Vd_els-Ro<=R_vd_s:
             VNP_e=True
    else:
        VNP_e=False
    capacite_portante=(q_net_s*ie_u2)/(2.3*1.2)+qo
    capacite_portante=capacite_portante/1000  #Mpa
    return{
        'hr':round(hr,2),
        'De':round(De,2),
        'Kp':round(Kp,2),
        'Ro':round(Ro,2),
        'ple_eq':round(ple_eq,3),
        'i_delta_u1':round(i_delta_u1,2),
        'i_delta_u2':round(i_delta_u2,2),
        'i_delta_s':round(i_delta_s,2),
        'i_beta':round(i_beta,2),
        'q_net_u1':round(q_net_u1,3),
        'q_net_u2':round(q_net_u2,3),
        'q_net_s':round(q_net_s,3),
        'capacité portante':round(capacite_portante,3),
        'VNP_u1':VNP_u1,
        'VNP_u2':VNP_u2,
        'VNP_e':VNP_e,
        'R_vd_u1':round(R_vd_u1,2),
        'R_vd_u2':round(R_vd_u2,2),
        'R_vd_s':round(R_vd_s,2)
    }
# res=Calcul_capacite_portante_SF(Md_elu1=0,Md_elu2=0,Md_els=0,Vd_elu1=1000,Vd_elu2=1000,Vd_els=1000,Hd_elu1=0,Hd_elu2=0,Hd_els=0,Ls=2.3,D=2,phi_prime=35,gamma_sol=15,c_prime=0,d=0,beta_i=0,a=0.2,b=0.02,c=1.3,Kpo=0.8,Kp_max=1.022,pl1=0.283,pl2=0.34,pl3=0.383,pl4=0.831,pl5=0.624,pl6=0.569,pl7=0.583,pl8=0.599,pl9=1.013,pl10=0.993,pl11=1.026,pl12=0.783,pl13=0.927,pl14=1.038,pl15=0.917,pl16=0.917)
# print("res:",res)
# res1=Calcul_capacite_portante_SF(273.6,165.5,207.7,688.8,510.2,510.2,184.5,136.7,136.7,6.3,1,35,19,0,100,45,0.2,0.02,1.3,0.8,1.022,0.8,1.5,3.5,3.1,3.7,3.9,3.5,4.3,4.0,4.1,4.5,4.2,5,5,5,5)
# print("res1:",res1)