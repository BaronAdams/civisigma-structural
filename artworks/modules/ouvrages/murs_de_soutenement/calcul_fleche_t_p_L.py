import math
from sympy import symbols,Piecewise,integrate,Poly,diff
def calcul_fleche(fck,Hv,Eo,Er,Es,He,beta,gamma_sol,phi_prime, p1,q1,p2,q2,dph):
    """Cette fonction calcule et renvois les valeurs des fleche dans les sections S1,S4,S5,S5,S6 d'un mur en T ou 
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
    fcm=fck+8
    Ecm=22000*(fcm/10)**0.3
    Io=(1/12)*1*Eo**3
    iner=1/(Ecm*Io)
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
    
    if Hv<dph*math.tan(phi_prime_rad):
        q_s=Ka*(p1+0.3*q1)*1
    else:
        q_s=Ka*(p1+p2+0.3*(q1+q2))*1
    q_sol=Ka*gamma_sol*Hv*1
    q_eau=gamma_eau*He*1
    #Réactions d'appui
    He=He-Es
    XA=(1/2)*Ka*gamma_sol*Hv**2+(1/2)*gamma_eau*He**2+Ka*q_s*Hv
    YA=0
    MA=(1/6)*q_sol*Hv**2+(1/6)*q_eau*He**2+(1/2)*q_s*Hv**2
    #Découpage par tronçon
    y=symbols('y')
    M=Piecewise(
        ((1/6)*gamma_eau*(He-y)**3+(1/6)*Ka*gamma_sol*(Hv-y)**3+(1/2)*q_s*(Hv-y)**2,(0<=y) & (y<=He)),
        ((1/6)*Ka*gamma_sol*(Hv-y)**3+(1/2)*q_s*(Hv-y)**2,y>He)
    )
    Q=Piecewise(
      ((1/2)*gamma_eau*(He-y)**2+(1/2)*Ka*gamma_sol*(Hv-y)**2+Ka*q_s*(Hv-y),(0<=y) & (y<=He)) ,
      ((1/2)*Ka*gamma_sol*(Hv-y)**2+Ka*q_s*(Hv-y),y>He)
    )
    h= (1*(Eo+(b*(Hv-y))/Hv)**3)/12
    H=integrate(h,y)
    print("H(y)=",H)
    # G=Piecewise(
    #   ((1/(Ecm*((1*(Eo+(b*(Hv-y))/Hv)**3)/12)))*((1/2)*gamma_eau*(He-y)**2+(1/2)*Ka*gamma_sol*(Hv-y)**2+Ka*q_s*(Hv-y)),(0<=y) & (y<=He)) ,
    #   ((1/(Ecm*((1*(Eo+(b*(Hv-y))/Hv)**3)/12)))*(1/2)*Ka*gamma_sol*(Hv-y)**2+Ka*q_s*(Hv-y),y>He)
    # )
    G=Piecewise(
      ((iner)*((1/2)*gamma_eau*(He-y)**2+(1/2)*Ka*gamma_sol*(Hv-y)**2+Ka*q_s*(Hv-y)),(0<=y) & (y<=He)) ,
      ((iner)*(1/2)*Ka*gamma_sol*(Hv-y)**2+Ka*q_s*(Hv-y),y>He)
    )
    teta=integrate(G,y)
    f=integrate(teta,y)
    M_prime=diff(M,y)
    f_adm=(100*Hv)/250
    f_max=f.subs(y,Hv)
    f_max=f_max/1000
    f_max=100*f_max  # en cm
    M_max=M.subs(y,0)
    V_max=M_prime.subs(y,0)
    return{
        'f_adm':round(f_adm,3),
        'f_max':round(f_max,3),
        'Ecm':round(Ecm,2),
        'Io':round(Io,2),
        'iner':round(iner,2),
        'M_max':round(M_max,2),
        'V_max':round(V_max,2),
        'MA':round(MA,2)
    }
