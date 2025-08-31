import math

def Calcul_Rpd_Rhd(Eo,Er,Hd,Vd,phi_prime,Cu_k,gamma_sol, CDD,CDR,PCB,Kp,Ls,D):
     """Cette fonction calcule, renvoi les valeurs de Rpd,Rhd et indique si la condition de non glissement
     est vérifiée
    Args:
        Vd(réel): Valeur de calcul de la résultante verticale selon la combinaison (KN)
        Vd(réel): Valeur de calcul de la résultante horizontale selon la combinaison (KN) 
        CDD(carractère):Indique la situation de projet selon que nous soyons en conditions drainnées ou non drainée
        CDR(carractère):Indique si le mur est préfabriqué(P) ou coulé sur place (CEP)
        Cu_k(réel)!:Valeur carractéristique de la cohésion drainnée
        Ls(réel): Largeur de la semelle(m)
        phi_prime(réel): Angle de frottement critique du sol de fondation
        gamma_sol(réel):Poids volumique du sol de remblais
        D(réel):Profondeur d'ancrage de la semelle
    """
   
     A_prime=Ls
     gamma_Rh=1.1  #ELU  fondamentaux en situation durable ou transitoire
     gamma_Rdh=0.9  #   Coéfficient de modele lié à l'estimation de la resistance ultime au glissement
     
     if CDR == "Préfabriqué":
        delta_ak=2*phi_prime/3
     else:
         delta_ak=phi_prime
     
             
     delta_ak_rad=math.radians(delta_ak)
     
     if CDD=="Drainées":
         Rhd=(Vd*math.tan(delta_ak_rad))/(gamma_Rh*gamma_Rdh)
     else:
         Rhd=min(0.4*Vd,(1/(gamma_Rh*gamma_Rdh))*A_prime*Cu_k)   
        
     if not PCB:
         Rpd=0    
     else:
         Rpd=Kp*gamma_sol*((D)/2)**2 
    
     if Hd<=Rhd+Rpd:
          CDNG = True
     else:
         CDNG=False
     return{
             'Rhd':round(Rhd,3),
             'Rpd':round(Rpd,3),
             'Condition de non glissement':CDNG   
         }
         
# res=Calcul_Rpd_Rhd(0.2,0.35,59,330.3,30,0,20,"Drainées","Coulé en place",True,0.333,3.2,1.2)       
# print("res:",res)

