import math

from sympy import symbols ,Eq,solve


def Calcul_contraintes_ElLS_PR(As1,As2,Mels,bw,h,fck,fyk,C,phi, alpha_e,MF):
    """Cette fonction calcule et renvoi 
    Args:
        h(réel): Hauteur totale de la poutre (cm)
        b(réel):Largeur de la pourtre en cm
        As1(réel): Section d'acier en zone tendu(cm²)
        As2(réel): Section d'acier en zone comprimée(cm²)
        Mels(réel): Moment à l'état limite de service(KN.m)
        C(réel): Enrobage (mm)
        phi(réel): Diamètre moyen des armatures (mm)  
        alpha_e(réel):Coefficient d'équivalence=Es/Ec,eff
        MF:maitrise de la fissuration(OUI,NON)
    """
    bw=bw/100
    h=h/100
    As1=As1/1e4
    As2=As2/1e4
    C=C/1e3
    phi=phi/1e3
    d=h-(C+phi/2)
    d_pr=C+phi/2
    Mels=Mels/1000

    Ach=bw*h+alpha_e*(As1+As2)
    v_prime=(((bw/2)*h**2)+alpha_e*(As1*d**2+As2*d_pr**2))/Ach
    v=h-v_prime
    Ich=(bw/3)*h**3+alpha_e*(As1*d**2+As2*d_pr**2)-Ach*v_prime**2
    sigma_ct=(Mels*v)/Ich
    if fck<=50:
        fctm=0.3*(fck)**(2/3)
    else:
        fcm=fck+8
        fctm=2.2*math.log(1+fcm/10)
        
    if MF:
        fct_eff=fctm 
    else: 
        h=1000*h
        fct_eff=  max(fctm,(1.6-h/1000)*fctm)
    if sigma_ct<=fct_eff:
        sigma_c=(Mels*v_prime)/(Ich)
        sigma_s2=alpha_e*(Mels*(v_prime-d_pr))/Ich
        sigma_s1=alpha_e*(Mels*(d-v_prime))/Ich
    else:
        a=bw/2
        b=alpha_e*(As1+As2)
        c=-alpha_e*(As1*d+As2*d_pr)
        delta=b**2-4*a*c
        x1=(-b+math.sqrt(delta))/(2*a)
        Icf=(bw/3)*x1**3+alpha_e*As2*(x1-d_pr)**2+alpha_e*As1*(d-x1)**2
        K=Mels/Icf
        sigma_c=K*x1
        sigma_s2=alpha_e*K*(x1-d_pr)
        sigma_s1=alpha_e*K*(d-x1)
    sigma_s=max(sigma_s1,sigma_s2)
    sigma_cmax=0.6*fck
    sigma_smax=0.8*fyk
    #Si sigma_cmax<=sigma_c , il faut redimentionner la section de beton
    if sigma_c>sigma_cmax:
        Limitation_contrainte="Non vérifiée dans le beton,il faut redimensionner la section"
        x=(d*alpha_e)/((sigma_smax/sigma_cmax)+alpha_e)
        print("x,Mels:",x,Mels)
        b_c=(2*Mels)/(x*sigma_cmax*(d-x/3))
        As2_c=x*((Mels-(1/2)*bw*x*sigma_cmax*(d-x/3))/(sigma_cmax*(x-d_pr)*(d-d_pr)*alpha_e))
        As1_c=(As2_c*sigma_cmax*(x-d_pr))/(sigma_smax*x*alpha_e)+(bw*x*sigma_cmax)/(2*sigma_smax)
        As1_c=As1_c*1e4
        As2_c=As2_c*1e4
        print("La limitation de contrainte n'est pas vérifiée dans le beton,il faut redimensionner la section du béton ou les aciers comprimés ;\
              Vous pouvez passer de la largeur ",100*bw,"cm à une largeur au moins égale à",math.ceil(b_c*100),"cm et refaire le calcul ou alors\
                  vous prenez en section comprimée As2=",As2_c,"cm² et en zone tendu As1=",As1_c,"cm²; Vous pouvez également passer de la hauteur"\
                      ,100*h,"cm à une hauteur au moins égale à",math.ceil(100*b_c*h/bw))
        
    elif sigma_c<=sigma_cmax and max(sigma_s1,sigma_s2)>=sigma_smax:
            a1=(b*sigma_smax)/(6*alpha_e)
            a2=-(b*d*sigma_smax)/(2*alpha_e)
            a3=-(Mels+As2*sigma_smax*(d-d_pr))
            a4=Mels*d+As2*sigma_smax*d_pr*(d-d_pr)
            x=symbols('x')
            eq=Eq(a1*x**3+a2*x**2+a3*x+a4,0)
            x=max(solve(eq,x))
            if (x*sigma_cmax)/(alpha_e*(d-x))>=sigma_cmax:
                x=(d*alpha_e)/((sigma_smax/sigma_cmax)+alpha_e)
                b_c=(2*Mels)/(x*sigma_cmax*(d-x/3))
                print("La limitation de contrainte est vérifié dans le béton mais pas dans l'acier ,il faut redimensionner les aciers tendus ; \
                    Cela conduit dans ce cas à un dépassement de contraintes dans le béton avec sigma_c=",(x*sigma_cmax)/(alpha_e*(d-x)),"il faut alors\
                        redimentionner la section de béton\
                    Vous pouvez passer de la largeur ",100*bw,"cm à une largeur au moins égale à",math.ceil(b_c*100),"cm et refaire le calcul ou alors\
                   Vous pouvez également passer de la hauteur",100*h,"cm à une hauteur au moins égale à",math.ceil(100*b_c*h/bw))
            else:
                As1_c=(b*x**2)/(2*alpha_e*(d-x))+As2*(x-d_pr)/(d-x)  
                print("La limitation de contrainte est vérifié dans le béton mais pas dans l'acier ,il faut redimensionner les aciers tendus ; \
                    il faudra prendre en zone tendu une section As1 au moins égale à",As1_c)
    else:
        print( "La limitation de contraintes est vérifiée dans le béton et dans l'acier " )        
    return{
        'sigma_c':round(sigma_c,2),
        'sigma_s':round(sigma_s,2),
        'sigma_s1':round(sigma_s1,2),
        'sigma_s2':round(sigma_s2,2),
        'sigma_cmax':round(sigma_cmax,2),
        'sigma_smax':round(sigma_smax,2)
    }
# res=Calcul_contraintes_ElLS_PR(As1=9.72,As2=0,Mels=146.3,bw=18,h=60,fck=25,fyk=500,C=40,phi=20,alpha_e=15,MF=1)
# print("res:",res)

def Redimensionnement_section_beton(As1,As2,Mels,bw,h,fck,fyk,C,phi, alpha_e):
  """Cette fonction calcule et renvois les dimensions ou les sections d'acier correctrices lorsque la limitation de contraintes dans le béton n'est pas vérifiée
       Args:
        h(réel): Hauteur totale de la poutre (cm)
        b(réel):Largeur de la pourtre en cm
        As1(réel): Section d'acier en zone tendu(cm²)
        As2(réel): Section d'acier en zone comprimée(cm²)
        Mels(réel): Moment à l'état limite de service(KN.m)
        C(réel): Enrobage (mm)
        phi(réel): Diamètre moyen des armatures (mm)  
        alpha_e(réel):Coefficient d'équivalence=Es/Ec,eff
  
  
 """
  bw=bw/100
  h=h/100
  As1=As1/1e4
  As2=As2/1e4
  C=C/1e3
  phi=phi/1e3
  d=h-(C+phi/2)
  d_pr=C+phi/2
  sigma_cmax=0.6*fck
  sigma_smax=0.5*fyk
  x=(d*alpha_e)/((sigma_smax/sigma_cmax)+alpha_e)
  b_c=(2*Mels)/(x*sigma_cmax*(d-x/3))
  h_c=math.ceil(100*b_c*h/bw)
  b_c=math.ceil(b_c*100)
  As2_c=x*((Mels-(1/2)*b_c*x*sigma_cmax*(d-x/3))/(sigma_cmax*(x-d_pr)*(d-d_pr)*alpha_e))
  As1_c=(As2_c*sigma_cmax*(x-d_pr))/(sigma_smax*x*alpha_e)+(b_c*x*sigma_cmax)/(2*sigma_smax)
  As1_c=As1_c*1e4
  As2_c=As2_c*1e4
  return{
      'b_c':b_c,
      'h_c':h_c,
      'As2_c':As2_c,
      'As1_c':As1_c
  }