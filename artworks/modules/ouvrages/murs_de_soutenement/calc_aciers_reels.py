import math
   
def conversion_acier(Astheo,d,b): 
    """Cette fonction calcule et renvois pour une section théorique d'acier,
    le diamètre correspondant,la section réelle et l'espacement entre les barres
    args:
        Astheo(réel):Section d'acier théorique calculé (cm²)
        d(entier): Le diamètre des barres choisi par l'utilisateur(mm)
        b(réel):La base de l'élément à férrailler(cm)  
        b(réel):La base de l'élément à férrailler(cm)  
    """
    d=d/10
    p=math.pi
    n=(4*Astheo)/(p*d**2)
    n=int(math.ceil(n))
    esp=b/n
    esp=math.ceil(esp)
    Asreel=n*(p*(d)**2)/4
    res=str(n)+"HA"+str(int(10*d))
    return {
        'espacement':esp,
        'res':res,
        'As,réel':round(Asreel,2)
    }

# resultat=conversion_acier(20.6,20,100)
# print(resultat)