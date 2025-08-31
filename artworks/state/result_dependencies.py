RESULT_DEPENDENCIES = {
    "Bilans": {
        "Géométrie": ["epaisseur_tablier","epaisseur_piedroit","epaisseur_radier","nombre_ouvertures","largeur_ouverture","hauteur_ouverture"],
        "Terrains": ["angle_frottement_remblai","poids_volumique_remblai","type_sol_remblai"],
        "Chaussée": ["hauteur_remblai"]
    },
    "Ferraillage": {
        "Géométrie": ["epaisseur_tablier","epaisseur_piedroit","epaisseur_radier","nombre_ouvertures","largeur_ouverture","hauteur_ouverture"],
        "Matériau":["classe_exposition","c_nom","diametre_barre","classe_beton","classe_acier","classe_ciment"]
    }
}
