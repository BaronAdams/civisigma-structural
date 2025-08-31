import math

def Calcul_tassement_semelle_filante(L,B,D,Vd,gamma_sol,alpha,E1,E2,E3,E4,E5,E6,E7,E8,E9,E10,E11,E12,E13,E14,E15,E16):
    """ Cette fonction calcule et renvoit la valeur du tassement sous une semelle rectangulaire ou 
    carré à partir de la méthode préssiométrique
    
    Args:
        L(réel):Longueur de la semelle en (m)
        B(réel):Largeur de la semelle (m)
        alpha(réel):Coéfficient rhéologique représentatif du sol
        E1 à E16 (réels): Les modules d'young des tranches de largeur B/2 jusqu'à la profondeur 8B(MPa)
        Vd(réel):Valeurs de calcul à l'ELS en quasi permanent de la resultante des forces verticales
        D(réel):profondeur d'encrage de la semelle(m)
        gamma_sol(réel):Poids volumique du sol de fondation(KN/m3)
    """
    
    #Module préssiométrique Menard équivalent dans lse zones ou les déformations volumétriques sont prépondérentes(de 0 à B/2)
    Ec=E1
    
    #Module préssiométrique Menard équivalent dans lse zones ou les déformations de cisaillement sont prépondérentes(de 0 à B/2)
    
    E3_5=3/((1/E3)+(1/E4)+(1/E5))
    E6_8=3/((1/E6)+(1/E7)+(1/E8))
    E9_16=3/((1/E9)+(1/E10)+(1/E11)+(1/E12)+(1/E13)+(1/E14)+(1/E15)+(1/E16))
    Ed=3/((0.25/E1)+(0.3/E2)+(0.25/E3_5)+(0.1/E6_8)+(0.1/E9_16))
    
     #Coefficients de forme
     
    if 2>L/B>=1:
        lamda_c=1.1
        lamda_d=1.12
    elif 3>L/B>=2:
        lamda_c=1.2
        lamda_d=1.53
    elif 5>L/B>=3:
        lamda_c=1.3
        lamda_d=1.78
    elif 20>L/B>=5:
        lamda_c=1.4
        lamda_d=2.14
    else:
        lamda_c=1.5
        lamda_d=2.65
        
    L=1
    Bo=0.6
    A=L*B   
    #Contrainte éffective appliquée au sol par le murs
    q_prime=Vd/A  
    
    #Contraite verticale éffective au niveau de la base du mur avant travaux
    
    sigma_primevo=gamma_sol*D  
    
    #tassement sphérique
    Sc=(alpha/(9*Ec))*(q_prime-sigma_primevo)*lamda_c*B
    #tassement déviatorique
    Sd=(2/(9*Ed))*(q_prime-sigma_primevo)*Bo*(lamda_d*(B/Bo))**alpha
    Sf=Sd+Sc
    
    return {
        "q_prime:",round(q_prime,2),
        "sigma_primevo:",round(sigma_primevo),
        "Ec:",round(Ec,2),
        "Ed:",round(Ed,2), 
        "Sc:",round(Sc,2),
        "Sf:",round(Sd,2),
        "Sf:",round(Sf,2)
    }
res=Calcul_tassement_semelle_filante(100,6.3,1,509.96,0.333,15.1)