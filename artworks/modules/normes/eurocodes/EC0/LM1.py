import math

def diviser_chaussee_LM1(largeur_chaussee):
    if largeur_chaussee < 5.4 :
        largeur_bande = 3.0
        nb_voies = 1
    elif 5.4 <= largeur_chaussee < 6 :
        largeur_bande = largeur_chaussee/2
        nb_voies = 2
    else:
        largeur_bande = 3.0
        nb_voies = math.floor(largeur_chaussee/3)
        
    espacement_essieux = 1.2

    # Définition des charges pour chaque voie
    charges_voies = {
        1: {'charge_concentrée': 300, 'charge_répartie': 9},
        2: {'charge_concentrée': 200, 'charge_répartie': 2.5},
        3: {'charge_concentrée': 100, 'charge_répartie': 2.5}
    }

    bande_residuelle = round(largeur_chaussee - nb_voies * largeur_bande, 2)

    bandes = []
    for i in range(nb_voies):
        voie = i + 1
        charge_c = charges_voies[voie]['charge_concentrée']
        charge_r = charges_voies[voie]['charge_répartie']

        bande = {
            'voie_num': voie,
            'largeur': largeur_bande,
            'charges_concentrées': [
                {'valeur': charge_c, 'position_relative': 0},
                {'valeur': charge_c, 'position_relative': espacement_essieux}
            ],
            'charge_répartie': charge_r
        }
        bandes.append(bande)

    # Zone résiduelle (sans charges ponctuelles, charge répartie de 2.5)
    zone_residuelle = {}
    if bande_residuelle > 0:
        zone_residuelle = {
            'largeur': bande_residuelle,
            'charges_concentrées': [],
            'charge_répartie': 2.5
        }

    return {
        'largeur_chaussee': largeur_chaussee,
        'nombre_voies': nb_voies,
        'bande_residuelle': bande_residuelle,
        'bandes': bandes,
        'zone_residuelle': zone_residuelle
    }
