def calcul_sollicitations_panneau_dalle(lx, ly, g, q, e, A1x, A2x, A1y, A2y, type_panneau):
    gamma_beton = 25
    pp = e * gamma_beton
    pu = 1.35(g + pp) + 1.5*q
    ps = (g + pp) + q
    
    alpha = lx/ly
    if alpha < 0.4 :
        Mox_u, Mox_s = pu*lx**2 / 8, ps*lx**2 / 8
        Mtx_u, Mtx_s = Mox_u, Mox_s
        M1x_u, M2x_u, M1x_s, M2x_s = 0,0,0,0
        V1x_u, V2x_u, V1x_s, V2x_s = pu*lx/2, -pu*lx/2, ps*lx/2, -ps*lx/2
        Moy_u, Moy_s = 0,0
        Mty_u, Mty_s = Moy_u, Moy_s
        M1y_u, M2y_u, M1y_s, M2y_s = 0,0,0,0
        V1y_u, V2y_u, V1y_s, V2y_s = pu*ly/2, -pu*ly/2, ps*ly/2, -ps*ly/2
    else:
        µx = 1/8(1 + 2.4*alpha**3)
        µy = alpha**3(1.9 - 0.9*alpha)
        Mox_u, Mox_s = µx * pu * lx**2, µx * ps * lx**2
        Moy_u, Moy_s = µy * Mox_u, µy * Mox_s
        
        if type_panneau == "isolé":
            Mtx_u, Mtx_s = Mox_u, Mox_s
            M1x_u, M2x_u, M1x_s, M2x_s = 0,0,0,0
            Mty_u, Mty_s = Moy_u, Moy_s
            M1y_u, M2y_u, M1y_s, M2y_s = 0,0,0,0
        
        else :
            if A1x == "rive" and A2x == "intermédiaire":
                Mtx_u, Mtx_s = 0.85*Mox_u, 0.85*Mox_s
                M1x_u, M2x_u, M1x_s, M2x_s = -0.4*Mox_u,-0.5*Mox_u,-0.4*Mox_s,-0.5*Mox_s
            elif A1x == "intermédiaire" and A2x == "rive":
                Mtx_u, Mtx_s = 0.85*Mox_u, 0.85*Mox_s
                M1x_u, M2x_u, M1x_s, M2x_s = -0.5*Mox_u, -0.4*Mox_u, -0.5*Mox_s, -0.4*Mox_s
            elif A1x == "intermédiaire" and A2x == "intermédiaire":
                Mtx_u, Mtx_s = 0.75*Mox_u, 0.75*Mox_s
                M1x_u, M2x_u, M1x_s, M2x_s = -0.5*Mox_u, -0.5*Mox_u, -0.5*Mox_s, -0.5*Mox_s
                
            if A1y == "rive" and A2y == "intermédiaire":
                Mty_u, Mty_s = 0.85*Moy_u, 0.85*Moy_s
                M1y_u, M2y_u, M1y_s, M2y_s = min(-0.4*Moy_u, -0.4*Mox_u), min(-0.5*Moy_u, -0.5*Mox_u), min(-0.4*Moy_s, -0.4*Mox_s), min(-0.5*Moy_s, -0.5*Mox_s)
            elif A1y == "intermédiaire" and A2y == "rive":
                Mty_u, Mty_s = 0.85*Moy_u, 0.85*Moy_s
                M1y_u, M2y_u, M1y_s, M2y_s = min(-0.5*Moy_u, -0.5*Mox_u), min(-0.4*Moy_u, -0.4*Mox_u), min(-0.5*Moy_s, -0.5*Mox_s), min(-0.4*Moy_s, -0.4*Mox_s)
            elif A1y == "intermédiaire" and A2y == "intermédiaire":
                Mty_u, Mty_s = 0.75*Moy_u, 0.75*Moy_s
                M1y_u, M2y_u, M1y_s, M2y_s = min(-0.5*Moy_u, -0.5*Mox_u), min(-0.5*Moy_u, -0.5*Mox_u), min(-0.5*Moy_s, -0.5*Mox_s), min(-0.5*Moy_s, -0.5*Mox_s)
        
        V1x_u, V2x_u, V1x_s, V2x_s = pu*lx/2 * 2/(2+alpha), -pu*lx/2 * 2/(2+alpha), ps*lx/2 * 2/(2+alpha), -ps*lx/2 * 2/(2+alpha)
        V1y_u, V2y_u, V1y_s, V2y_s = min(pu*lx/3,V1x_u), min(-pu*lx/3,V2x_u), min(ps*lx/3,V1x_s), min(-ps*lx/3,V2x_s)   
    return {
        'M1x_u': round(M1x_u,2), 
        'M2x_u': round(M2x_u,2), 
        'M1x_s': round(M1x_s,2), 
        'M2x_s': round(M2x_s,2),
        'Mtx_u' : round(Mtx_u,2),
        'Mtx_s' : round(Mtx_s,2),
        'V1x_u' : round(V1x_u,2), 
        'V2x_u' : round(V2x_u,2), 
        'V1x_s' : round(V1x_s,2), 
        'V2x_s' : round(V2x_s,2),
        'M1y_u': round(M1y_u,2), 
        'M2y_u': round(M2y_u,2), 
        'M1y_s': round(M1y_s,2), 
        'M2y_s': round(M2y_s,2),
        'Mty_u' : round(Mty_u,2),
        'Mty_s' : round(Mty_s,2),
        'V1y_u' : round(V1y_u,2), 
        'V2y_u' : round(V2y_u,2), 
        'V1y_s' : round(V1y_s,2), 
        'V2y_s' : round(V2y_s,2)
    }       
        
    