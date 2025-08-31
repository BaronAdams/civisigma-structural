import math
def Limite_excentrement(Md_elu1,Md_elu2,Md_els,Vd_elu1,Vd_elu2,Vd_els,Ls):
    """Cette fonction calcule, renvoi la valeur de l'excentrement ed et indique si la condition 
    de limitation d'excentrementest vérifié pour les différentes combinaisons
     e
    Args:
        Vd(réel): Valeur de calcul de la résultante verticale selon la combinaison (KN)
        Md(réel): Valeur de calcul de la résultante des moments par rapport au 
        centre géométrique de la semelle selon la combinaison (KN.m) 
        Ls(réel):Largeur de la semelle(m)
       
    """
    ed_u1=Md_elu1/Vd_elu1
    ie_u1=1-2*ed_u1/Ls
    ed_u2=Md_elu2/Vd_elu2
    ie_u2=1-2*ed_u2/Ls
    ed_s=Md_els/Vd_els
    ie_s=1-2*ed_s/Ls
    if ie_u1>=1/15:
        LEelu1=True
    else:
        LEelu1=False
    if ie_u2>=1/15:
        LEelu2=True
    else:
        LEelu2=False
    
    if ie_s>=1/2:
        LEels=True
    else:
        LEels=False
    return{
        'ed_u1':round(ed_u1,3),
        'ed_u2':round(ed_u2,3),
        'ed_s':round(ed_s,3),
        'ie_u1':round(ie_u1,3),
        'ie_u2':round(ie_u2,3),
        'ie_s':round(ie_s,3),
        'LEelu1':LEelu1,
        'LEelu2':LEelu2,
        'LEels':LEels
    }
# res_limite_excentrement=Limite_excentrement(36,30,27,384.6,354,300,3.2)
# print("res:",res_limite_excentrement)