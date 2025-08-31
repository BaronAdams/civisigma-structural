from sympy import symbols, Eq, linsolve
import numpy as np

def calcul_moments_encastres_sous_P(a,p,l):
    """Cette fonction permet de calculer les moments encastrés aux appuis d'une travée de longueur l soumise 
       à une charge ponctuelle P séparée d'une distance a de l'extremité gauche de la travée
    """
    b = l - a
    M1 = p * a * b**2 / l**2
    M2 = p * a**2 * b / l**2
    return {
        'M_1':M1,
        'M_2':M2
    }

def calcul_reactions_dues_aux_moments_aux_appuis(l,M1,M2):
    """Cette fonction permet de trouver les reactions crées dans une poutre
    soumise à un moment M1 à son extremité gauche et M2 à son extremité droite

    Args:
        l (float): Longueur de la poutre en mètres (m)
        M1 (float): Moment à l'appui gauche en KN.m
        M2 (float): Moment à l'appui droit en KN.m
    """
    R2 = (M1 + M2)/l
    R1 = -R2
    
    return {
        'R1':round(R1,2),
        'R2':round(R2,2)
    }
    
def calcul_moment_en_travee_dues_aux_moments_aux_appuis(x,l,M1,M2):
    Mx = M1*(1 - x/l) +  M2*x/l
    return Mx

def calcul_moment_max_en_travee_dues_aux_moments_aux_appuis(l,M1,M2):
    range_values = np.arange(0,1.0*l,0.02*l)
    Mmax = 0
    for x in range_values:
        Mx = calcul_moment_en_travee_dues_aux_moments_aux_appuis(x,l,M1,M2)
        if abs(Mx) > abs(Mmax):
            Mmax = Mx
            xmax = x
    return {'Mmax':round(Mmax,2), 'x_max':round(xmax,3)}

def calcul_moment_en_travee_dues_aux_moments_aux_appuis(x,l,M1,M2):
    Mx = M1*(1 - x/l) +  M2*x/l
    return Mx

def calcul_effort_tranchant_dues_aux_moments(l,M1,M2):
    return (M2 - M1)/l

def calcul_moment_en_travee_sous_charge_P(x,a,l,p,M1,M2):
    """Ce programme par de calculer le moment d'un point x d'une travee de longueur l 
        soumise à une charge ponctuelle d'intensité P

    Args:
        x (float): Position du point dont on cherche le moment dans la travée
        a (float): Distance de la première charge ponctuelle à l'extrémité gauche de la travée
        l (float): Portée de la travée
        p (float): Valeur de la charge P
        M1 (float): Moment à l'appui gauche de la travée
        M2 (float): Moment à l'appui droit de la travée
    """
    moment_isostatique = 0
    if 0 <= x <= a :
        moment_isostatique = p * (l-a) * x /l 
    elif a < x <= l :
        moment_isostatique =  p * a * (1 - x/l)
    
    moment_en_travee_dues_aux_moments_aux_appuis = calcul_moment_en_travee_dues_aux_moments_aux_appuis (x,l,M1,M2)       
    Mx = moment_en_travee_dues_aux_moments_aux_appuis + moment_isostatique
    return Mx

def calcul_moment_max_en_travee_sous_charge_P(a,l,p,M1,M2):
    """Ce programme par de calculer le moment max d'une travee de longueur l 
        soumise à une charge ponctuelle d'intensité P

    Args:
        a (float): Distance de la première charge ponctuelle à l'extrémité gauche de la travée
        l (float): Portée de la travée
        p (float): Valeur de la charge P
        M1 (float): Moment à l'appui gauche de la travée
        M2 (float): Moment à l'appui droit de la travée
    """
    Mmax = 0
    x_max = 0
    arr = np.arange(0, 1.02*l, 0.02*l)
    for x in arr:
        Mx = calcul_moment_en_travee_sous_charge_P(x,a,l,p,M1,M2)
        if abs(Mx) > abs(Mmax):
            Mmax = Mx
            x_max = x
    
    return {'Mmax':round(Mmax,2), 'x_max':x_max}

def calcul_effort_tranchant_sous_charge_P(x,a,l,p,M1,M2):
    """Ce programme par de calculer l'effort tranchant d'un point x d'une travee de longueur l 
        soumise à une charge ponctuelle d'intensité P

    Args:
        x (float): Position du point dont on cherche le moment dans la travée
        a (float): Distance de la première charge ponctuelle à l'extrémité gauche de la travée
        l (float): Portée de la travée
        p (float): Valeur de la charge P
        M1 (float): Moment à l'appui gauche de la travée
        M2 (float): Moment à l'appui droit de la travée
    """
    effort_tranchant_isostatique = 0
    if 0 <= x <= a :
        effort_tranchant_isostatique = -p * (l-a) /l
    elif a < x <= l :
        effort_tranchant_isostatique =  p * a /l
        
    Vx = (M2 - M1)/l + effort_tranchant_isostatique
    return Vx

def calcul_reaction_aux_appuis_sous_charges_P(a,l,p,M1,M2):
    """Ce programme par de calculer les reactions aux appuis d'une travee de longueur l 
        soumise à une charges ponctuelle d'intensité P

    Args:
        a (float): Distance de la première charge ponctuelle à l'extréité gauche de la travée
        l (float): Portée de la travée
        p (float): Valeur de la charge P
        M1 (float): Moment à l'appui gauche de la travée
        M2 (float): Moment à l'appui droit de la travée
    """
    reactions_dues_aux_moments = calcul_reactions_dues_aux_moments_aux_appuis(l,M1,M2)
    R1 = (M2 - M1)/l + p *(l - a) /l
    R2 = reactions_dues_aux_moments['R2'] + p *a /l
            
    return {
        'R1':R1,
        'R2':R2
    }

def calcul_moments_encastres_sous_2P(a,b,p,l,EI=5e3):
    """Cette fonction permet de calculer les moments encastrés aux appuis d'une travée de longueur l soumise 
       à un couple de charges ponctuelle P et P dont la première charge est séparé d'une distance a de l'extremité 
       gauche de la travée, la deuxième charge est séparée d'une distance b de la première charge
    """
    M1, M2 = symbols('M_1 M_2')
    
    expra1 = lambda x : p/l * (2*l - 2*a - b) * (x**2 / 2  - x**3 / (3*l))
    expra2 = lambda x : (p/l * (2*l - 2*a - b) - p)*(x**2 / 2  - x**3 / (3*l)) + p*a*(x - x**2 / (2*l))
    expra3 = lambda x : (p/l * (2*l - 2*a - b) - 2*p)*(x**2 / 2  - x**3 / (3*l)) + p*(2*a + b)*(x - x**2 / (2*l))

    exprb1 = lambda x : p/l**2 * (2*l - 2*a - b) * x**3 / 3
    exprb2 = lambda x : (p/l * (2*l - 2*a - b) - p) * x**3 / (3*l) + p*a* x**2/(2*l)
    exprb3 = lambda x : (p/l * (2*l - 2*a - b) - 2*p) * x**3 / (3*l) + p*(2*a + b)* x**2/(2*l)

    # theta_a_expr = (- 1/(EI)) * ( Integral(expra1, (x,0,a)) + Integral(expra2, (x,a,a+b)) + Integral(expra3, (x,a+b,l)) )
    coef_a = - 1 * ( expra1(a) - expra1(0) + expra2(a+b) - expra2(a) + expra3(l) - expra3(a+b) )
    # theta_a =  coef_a/(EI)

    # theta_b_expr =  1/(EI) * ( Integral(exprb1, (x,0,a)) + Integral(exprb2, (x,a,a+b)) + Integral(exprb3, (x,a+b,l)) )
    coef_b = exprb1(a) - exprb1(0) + exprb2(a+b) - exprb2(a) + exprb3(l) - exprb3(a+b)
    # theta_b =   coef_b /(EI)

    # simp_a = simplify(expr=theta_a)
    # simp_b = simplify(expr=theta_b)
    # print("Simplified: ",simp)
    # print("Simplified (L/3): ",simp_l3)
    eq1 = Eq(2*M1 + M2, - coef_a * 6 /l)
    eq2 = Eq(M1 + 2*M2, coef_b * 6 /l)
    sol = linsolve((eq1,eq2),(M1,M2))
    print(sol)
    results = {}
    for k in sol:
        if len(k) == 2:
            results["M_1"] = round(k[0],2)
            results["M_2"] = round(k[1],2)
    return results

def calcul_moment_en_travee_sous_charges_2P(x,a,b,l,p,M1,M2):
    """Ce programme par de calculer le moment d'un point x d'une travee de longueur l 
        soumise à 2 charges ponctuelles de même intensité P

    Args:
        x (float): Position du point dont on cherche le moment dans la travée
        a (float): Distance de la première charge ponctuelle à l'extréité gauche de la travée
        b (float): Distance de la première charge ponctuelle à la deuxième charge ponctuelle
        l (float): Portée de la travée
        p (float): Valeur de la charge P
        M1 (float): Moment à l'appui gauche de la travée
        M2 (float): Moment à l'appui droit de la travée
    """
    moment_isostatique = 0
    if b < l:
        if a > l-b :
            raise Exception(f"a ne doit pas depasser {l-b}")
        else:
            if 0 < x and x <= a :
                moment_isostatique = p * x * (2*l - 2*a - b)/l 
            elif a < x <= a + b :
                moment_isostatique =  p * x * (2*l - 2*a - b)/l  - p *( x- a)
            elif a + b < x <= l:
                moment_isostatique =  p * x * (2*l - 2*a - b)/l  - p *( x- a) - p*(x - a - b)
    else:
        if a > l :
            raise Exception(f"a ne doit pas depasser {l}")
        else:
            if 0 < x and x <= a :
                moment_isostatique = p * (l-a) * x /l 
            elif a < x <= l :
                moment_isostatique =  p * a * (1 - x/l)  
    
    moment_en_travee_dues_aux_moments_aux_appuis = calcul_moment_en_travee_dues_aux_moments_aux_appuis (x,l,M1,M2)       
    Mx = moment_en_travee_dues_aux_moments_aux_appuis + moment_isostatique
    return Mx

def calcul_moment_max_en_travee_sous_charges_2P(a,b,l,p,M1,M2):
    """Ce programme par de calculer le moment max d'une travee de longueur l 
        soumise à 2 charges ponctuelles de même intensité P

    Args:
        x (float): Position du point dont on cherche le moment dans la travée
        a (float): Distance de la première charge ponctuelle à l'extréité gauche de la travée
        b (float): Distance de la première charge ponctuelle à la deuxième charge ponctuelle
        l (float): Portée de la travée
        p (float): Valeur de la charge P
        M1 (float): Moment à l'appui gauche de la travée
        M2 (float): Moment à l'appui droit de la travée
    """
    Mmax = 0
    x_max = 0
    

    if b < l:
        range_values = np.arange(0, round(1.0*(l - b),2), round(0.02 * (l - b),2))
    else:
        range_values = np.arange(0, round(1.0 *l,2) , round(0.02 * l,2))
        
    for x in range_values:
        Mx = calcul_moment_en_travee_sous_charges_2P(x,a,b,l,p,M1,M2)
        if abs(Mx) > abs(Mmax):
            Mmax = Mx
            x_max = x
    
    return {'Mmax':round(Mmax,2), 'x_max':x_max}

def calcul_effort_tranchant_sous_charge_2P(x,a,b,l,p,M1,M2):
    """Ce programme par de calculer l'effort tranchant d'un point x d'une travee de longueur l 
        soumise à 2 charges ponctuelles de même intensité P

    Args:
        x (float): Position du point dont on cherche le moment dans la travée
        a (float): Distance de la première charge ponctuelle à l'extréité gauche de la travée
        b (float): Distance de la première charge ponctuelle à la deuxième charge ponctuelle
        l (float): Portée de la travée
        p (float): Valeur de la charge P
        M1 (float): Moment à l'appui gauche de la travée
        M2 (float): Moment à l'appui droit de la travée
    """
    effort_tranchant_isostatique = 0
    if b < l:
        if a > l-b :
            raise Exception(f"a ne doit pas depasser {l-b}")
        else:
            if 0 < x and x <= a :
                effort_tranchant_isostatique = - p * (2*l - 2*a - b)/l 
            elif a < x <= a + b :
                effort_tranchant_isostatique =  p * (-l + 2*a + b)/l 
            elif a + b < x <= l:
                effort_tranchant_isostatique =  p * (2*a + b)/l  
    else:
        if a > l :
            raise Exception(f"a ne doit pas depasser {l}")
        else:
            if 0 < x and x <= a :
                effort_tranchant_isostatique = p * (l-a)/l 
            elif a < x <= l :
                effort_tranchant_isostatique =  p * a / l
          
    Vx = (M2 - M1)/l + effort_tranchant_isostatique
    return Vx

def calcul_reaction_aux_appuis_sous_charges_2P(a,b,l,p,M1,M2):
    """Ce programme par de calculer les reactions aux appuis d'une travee de longueur l 
        soumise à 2 charges ponctuelles de même intensité P

    Args:
        a (float): Distance de la première charge ponctuelle à l'extréité gauche de la travée
        b (float): Distance de la première charge ponctuelle à la deuxième charge ponctuelle
        l (float): Portée de la travée
        p (float): Valeur de la charge P
        M1 (float): Moment à l'appui gauche de la travée
        M2 (float): Moment à l'appui droit de la travée
    """
    reactions_dues_aux_moments = calcul_reactions_dues_aux_moments_aux_appuis(l,M1,M2) 
    if b < l:
        if a > l-b :
            raise Exception(f"a ne doit pas depasser {l-b}")
        else:
            R1 = reactions_dues_aux_moments['R1'] + p * (2*l - 2*a - b)/l
            R2 = reactions_dues_aux_moments['R2'] + p * (2*a + b)/l
    else:
        if not 0 <= a < l :
            raise Exception(f"a ne doit pas depasser {l}")
        else:
            R1 = (M2 - M1)/l + p *(l - a) /l
            R2 = reactions_dues_aux_moments['R2'] + p *a /l
            
    return {
        'R1':R1,
        'R2':R2
    }

def calcul_moments_encastres_sous_q(q,l):
    """Cette fonction permet de calculer les moments encastrés aux appuis d'une travée de longueur l soumise 
       à une charge lineïque q le long de la travée
    """
    M1 = - q * l**2 / 12
    M2 = - q * l**2 / 12
    return {
        'M_1':M1,
        'M_2':M2
    }
    
def calcul_moment_en_travee_sous_charge_q(x,l,q,M1,M2):
    """Ce programme par de calculer le moment d'un point x d'une travee de longueur l 
        soumise à une charge linéïque d'intensité q repartie tout le long de la travée

    Args:
        x (float): Position du point dont on cherche le moment dans la travée
        l (float): Portée de la travée
        q (float): Valeur de la charge P
        M1 (float): Moment à l'appui gauche de la travée
        M2 (float): Moment à l'appui droit de la travée
    """
    moment_isostatique = q *x * (l-x) /2
            
    Mx = M1*(1 - x/l) + M2*x/l + moment_isostatique
    return Mx

def calcul_moment_max_en_travee_sous_charge_q(l,q,M1,M2):
    """Ce programme par de calculer le moment max en travee de longueur l 
        soumise à une charge linéïque d'intensité q repartie tout le long de la travée

    Args:
        x (float): Position du point dont on cherche le moment dans la travée
        l (float): Portée de la travée
        q (float): Valeur de la charge P
        M1 (float): Moment à l'appui gauche de la travée
        M2 (float): Moment à l'appui droit de la travée
    """
    moment_isostatique = q *l**2 /8
    x_max = l * (1/2 + (M2-M1)/(8*moment_isostatique))
            
    Mmax = (M1+ M2)/2 + moment_isostatique + (M2 - M1)**2 /(16 * moment_isostatique)
    return {'Mmax':Mmax, 'x_max':round(x_max,3)}
  
def calcul_effort_tranchant_sous_charge_q(x,l,q,M1,M2):
    """Ce programme par de calculer l'effort tranchant d'un point x d'une travee de longueur l 
        soumise à une charge linéïque d'intensité q repartie tout le long de la travée

    Args:
        x (float): Position du point dont on cherche le moment dans la travée
        l (float): Portée de la travée
        q (float): Valeur de la charge P
        M1 (float): Moment à l'appui gauche de la travée
        M2 (float): Moment à l'appui droit de la travée
    """
    effort_tranchant_isostatique = -q * (l/2 - x)
         
    Vx = (M2 - M1)/l + effort_tranchant_isostatique
    return Vx

def calcul_reaction_aux_appuis_sous_charges_q(l,q,M1,M2):
    """Ce programme par de calculer les reactions aux appuis d'une travee de longueur l 
        soumise à une charges linéïque q repartie sur toute sa longueur

    Args:
        l (float): Portée de la travée
        q (float): Valeur de la charge P
        M1 (float): Moment à l'appui gauche de la travée
        M2 (float): Moment à l'appui droit de la travée
    """
    reactions_dues_aux_moments = calcul_reactions_dues_aux_moments_aux_appuis(l,M1,M2)
    R1 = reactions_dues_aux_moments['R1'] + q *l /2
    R2 = reactions_dues_aux_moments['R2'] + q *l /2
            
    return {
        'R1':R1,
        'R2':R2
    }

def calcul_moments_encastres_sous_q1_q2(q1,q2,l):
    """Cette fonction permet de calculer les moments encastrés aux appuis d'une travée de longueur l soumise 
       à une charge trapézoïdale q1 et q2 aux extremités le long de la travée   

    Args:
        q1 (float): Charge linéïque à l'extemité gauche 
        q2 (float): Charge linéïque à l'extemité droite 
        l (float): la longueur de la travée du schema mécanique

    Returns:
        dict: Retourne un dictionnaire qui contient les valeurs des moments en appuis calculés
    """
    M1 = - (3*q1 + 2*q2) * l**2 / 60
    M2 = - (2*q1 + 3*q2) * l**2 / 60
    return {
        'M_1':M1,
        'M_2':M2
    }
        
def calcul_moment_en_travee_sous_charge_q1_q2(x, q1, q2, l, M1, M2):
    """_summary_

    Args:
        x (float): Position en travée
        q1 (float): _description_
        q2 (float): _description_
        l (float): _description_
        M1 (float): _description_
        M2 (float): _description_
    """
    V2 = (2*q2 + q1)*l/6
    moment_isostatique = -q2 * x**2 /2 - (q1 - q2)*x**3/(6*l) + V2*x
    Mx = M1*(1 - x/l) + M2*x/l + moment_isostatique
    return Mx

def calcul_moment_max_en_travee_sous_charge_q1_q2(q1, q2, l, M1, M2):
    """_summary_

    Args:
        q1 (float): _description_
        q2 (float): _description_
        l (float): _description_
        M1 (float): _description_
        M2 (float): _description_
    """
    Mmax = 0
    x_max = 0
    arr = np.arange(0, 1.02*l, 0.02*l)
    for x in arr:
        Mx = calcul_moment_en_travee_sous_charge_q1_q2(x,q1,q2,l,M1,M2)
        if abs(Mx) > abs(Mmax):
            Mmax = Mx
            x_max = x
    
    return {'Mmax':round(Mmax,2), 'x_max':x_max}

def calcul_effort_tranchant_sous_charge_q1_q2(x, q1, q2, l, M1, M2):
    """Ce programme par de calculer l'effort tranchant d'un point x d'une travee de longueur l 
        soumise à une charge linéïque d'intensité q repartie tout le long de la travée

    Args:
        x (float): Position du point dont on cherche le moment dans la travée
        l (float): Portée de la travée
        q1 (float): Valeur de la charge q1
        q2 (float): Valeur de la charge q2
        M1 (float): Moment à l'appui gauche de la travée
        M2 (float): Moment à l'appui droit de la travée
    """
    effort_tranchant_isostatique = -q1*x - (q2 - q1)*x**2 / (2*l)
         
    Vx = (M2 - M1)/l + effort_tranchant_isostatique
    return Vx

def calcul_moment_en_appuis_2travees_charges_uniformes(p1,p2,L1,L2):
    M0,M2 = 0,0
    M1 = -p2*L2**3 / 8*(L1+L2)  -p1*L1**3 / 8*(L1+L2)
    return{
        'M1':M0,
        'M2':round(M1,2),
        'M3':M2
    }
    
def calcul_moment_en_appuis_3travees_charges_uniformes(p1,p2,p3,L1,L2,L3):
    M0,M3 = 0,0
    M1, M2 = symbols('M_1 M_2')
    eq1 = Eq(2*M1*(L1+L2) + M2*L2, -p2*L2**3 / 4  -p1*L1**3 / 4)
    eq2 = Eq(M1*L2 + 2*M2*(L2+L3), -p3*L3**3 / 4  -p2*L2**3 / 4)
    sol = linsolve((eq1,eq2),(M1,M2))
    M1 = sol[M1]
    M2 = sol[M2]
    return{
        'M1':M0,
        'M2':round(M1,2),
        'M3':round(M2,2),
        'M4':M3
    }
    
def calcul_moment_en_appuis_4travees_charges_uniformes(p1,p2,p3,p4,L1,L2,L3,L4):
    M0,M4 = 0,0
    M1, M2, M3 = symbols('M_1 M_2 M_3')
    eq1 = Eq(2*M1*(L1+L2) + M2*L2, -p2*L2**3 / 4  -p1*L1**3 / 4)
    eq2 = Eq(M1*L2 + 2*M2*(L2+L3) + M3*L3, -p3*L3**3 / 4  -p2*L2**3 / 4)
    eq3 = Eq(M2*L3 + 2*M3*(L3+L4), -p4*L4**3 / 4  -p3*L3**3 / 4)
    sol = linsolve((eq1,eq2,eq3),(M1,M2,M3))
    M1 = sol[M1]
    M2 = sol[M2]
    M3 = sol[M3]
    return{
        'M1':M0,
        'M2':round(M1,2),
        'M3':round(M2,2),
        'M4':round(M3,2),
        'M5':M4,
    }
    
def calcul_moment_en_appuis_5travees_charges_uniformes(p1,p2,p3,p4,p5,L1,L2,L3,L4,L5):
    M0,M5 = 0,0
    M1, M2, M3, M4 = symbols('M_1 M_2 M_3 M_4')
    eq1 = Eq(2*M1*(L1+L2) + M2*L2, -p2*L2**3 / 4  -p1*L1**3 / 4)
    eq2 = Eq(M1*L2 + 2*M2*(L2+L3) + M3*L3, -p3*L3**3 / 4  -p2*L2**3 / 4)
    eq3 = Eq(M2*L3 + 2*M3*(L3+L4) + M4*L4, -p4*L4**3 / 4  -p3*L3**3 / 4)
    eq4 = Eq(M3*L4 + 2*M4*(L4+L5), -p5*L5**3 / 4  -p4*L4**3 / 4)
    sol = linsolve((eq1,eq2,eq3,eq4),(M1,M2,M3,M4))
    M1 = sol[M1]
    M2 = sol[M2]
    M3 = sol[M3]
    M4 = sol[M4]
    return{
        'M1':M0,
        'M2':round(M1,2),
        'M3':round(M2,2),
        'M4':round(M3,2),
        'M5':round(M4,2),
        'M6':M5,
    }

def calcul_moment_en_appuis_6travees_charges_uniformes(p1,p2,p3,p4,p5,p6,L1,L2,L3,L4,L5,L6):
    M0,M6 = 0,0
    M1, M2, M3, M4, M5 = symbols('M_1 M_2 M_3 M_4 M_5')
    eq1 = Eq(2*M1*(L1+L2) + M2*L2, -p2*L2**3 / 4  - p1*L1**3 / 4)
    eq2 = Eq(M1*L2 + 2*M2*(L2+L3) + M3*L3, -p3*L3**3 / 4  - p2*L2**3 / 4)
    eq3 = Eq(M2*L3 + 2*M3*(L3+L4) + M4*L4, -p4*L4**3 / 4  - p3*L3**3 / 4)
    eq4 = Eq(M3*L4 + 2*M4*(L4+L5) + M5*L5, -p5*L5**3 / 4  - p4*L4**3 / 4)
    eq5 = Eq(M4*L5 + 2*M5*(L5+L6), -p6*L6**3 / 4  - p5*L5**3 / 4)
    sol = linsolve((eq1,eq2,eq3,eq4,eq5),(M1,M2,M3,M4,M5))
    M1 = sol[M1]
    M2 = sol[M2]
    M3 = sol[M3]
    M4 = sol[M4]
    M5 = sol[M5]

    return{
        'M1':M0,
        'M2':round(M1,2),
        'M3':round(M2,2),
        'M4':round(M3,2),
        'M5':round(M4,2),
        'M6':round(M5,2),
        'M7':M6
    }
    
def calcul_moments_en_appuis_poutre_continue(p,L):
    if len(p) == len(L) == 2 :
        return calcul_moment_en_appuis_2travees_charges_uniformes(*p,*L)
    if len(p) == len(L) == 3 :
        return calcul_moment_en_appuis_3travees_charges_uniformes(*p,*L)
    if len(p) == len(L) == 4 :
        return calcul_moment_en_appuis_4travees_charges_uniformes(*p,*L)
    if len(p) == len(L) == 5 :
        return calcul_moment_en_appuis_5travees_charges_uniformes(*p,*L)
    if len(p) == len(L) == 6 :
        return calcul_moment_en_appuis_6travees_charges_uniformes(*p,*L)
