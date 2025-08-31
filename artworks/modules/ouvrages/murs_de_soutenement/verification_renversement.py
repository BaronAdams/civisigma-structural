def verification_renversement(resultats):
    # somme_moments_stabilisateurs_A = 0
    # somme_moments_destabilisateurs_A = 0

    # for val in dict(list(resultats.items())[19:39]).values():
    #     somme_moments_A += val
    #     if val > 0 :
    #         somme_moments_destabilisateurs_A += val
    #     else:
    #         somme_moments_stabilisateurs_A += val
    
    # if somme_moments_stabilisateurs_A / somme_moments_destabilisateurs_A  >= 1.5 :
    #     return True
    # else:
    #     return False
    Mstb_u1 = resultats['Mstb_u1']
    Mdstb_u1 = resultats['Mdstb_u1']
    Mstb_u2 = resultats['Mstb_u2']
    Mdstb_u2 = resultats['Mdstb_u2']
    Mstb_s= resultats['Mstb_s']
    Mdstb_s= resultats['Mdstb_s']
    if Mstb_u1/Mdstb_u1 >=1.5:
        Verification_renversement_ELU1=True
    else:
        Verification_renversement_ELU1=False
    
    if Mstb_u2/Mdstb_u2 >=1.5:
        Verification_renversement_ELU2=True
    else:
        Verification_renversement_ELU2=False
    
    if Mstb_s /Mdstb_s >=1.5:
        Verification_renversement_ELS=True
    else:
        Verification_renversement_ELS=False
        
    return {
        "VR_s" :Verification_renversement_ELS,
        "VR_u1" :Verification_renversement_ELU1,
        "VR_u2" :Verification_renversement_ELU2,
    }
