from pathlib import Path
import sys
# current_dir = Path(__file__).parent
# sys.path.append(str(current_dir.parent))
from artworks.modules.ouvrages.dalots.comp2.sollicitations import *

def bilans_2comp(et,er,ep,l,h,lr,donnees_sol_remblai):
            L = l + ep
            H = h + et/2 + er/2
            sollicitations_permanentes = calcul_sollicitations_sous_charges_permanentes_2comp(et,er,ep,l,h,donnees_sol_remblai) 
            moments_permanents = {
                (1, 2): {"type": "line", "valeurs":(sollicitations_permanentes["M12"], sollicitations_permanentes["Mmax_t_t1"],sollicitations_permanentes["M21"]), "positions": [sollicitations_permanentes["x_max_t_t1"]]},
                (2, 3): {"type": "line", "valeurs":(sollicitations_permanentes["M23"], sollicitations_permanentes["Mmax_t_t2"],sollicitations_permanentes["M32"]), "positions": [sollicitations_permanentes["x_max_t_t2"]]},
                (6, 5): {"type": "line", "valeurs":(sollicitations_permanentes["M65"], sollicitations_permanentes["Mmax_r_t1"],sollicitations_permanentes["M56"]), "positions": [sollicitations_permanentes["x_max_r_t1"]]},
                (5, 4): {"type": "line", "valeurs":(sollicitations_permanentes["M54"], sollicitations_permanentes["Mmax_r_t2"],sollicitations_permanentes["M45"]), "positions": [sollicitations_permanentes["x_max_r_t2"]]},
                (6, 1): {"type": "line", "valeurs":(sollicitations_permanentes["M61"], sollicitations_permanentes["Mmax_pg"],sollicitations_permanentes["M16"]), "positions": [sollicitations_permanentes["x_max_pg"]]},
                (5, 2): {"type": "line", "valeurs":(sollicitations_permanentes["M52"], sollicitations_permanentes["Mm_pi"],sollicitations_permanentes["M25"])},
                (4, 3): {"type": "line", "valeurs":(sollicitations_permanentes["M43"], sollicitations_permanentes["Mmax_pd"],sollicitations_permanentes["M34"]), "positions": [sollicitations_permanentes["x_max_pd"]]}
            } 
            
            tranchants_permanents = {
                (1, 2): [(0, sollicitations_permanentes['V12']), (L/2, 0), (L, sollicitations_permanentes['V21'])],
                (2, 3): [(0, sollicitations_permanentes['V23']), (L/2, 0), (L, sollicitations_permanentes['V32'])],
                (6, 5): [(0, sollicitations_permanentes['V65']), (L/2, 0), (L, sollicitations_permanentes['V56'])],
                (5, 4): [(0, sollicitations_permanentes['V54']), (L/2, 0), (L, sollicitations_permanentes['V45'])],
                (6, 1): [(0, sollicitations_permanentes['V61']), (H, sollicitations_permanentes['V16'])],
                (5, 2): [(0, sollicitations_permanentes['V52']), (H, sollicitations_permanentes['V25'])],
                (4, 3): [(0, sollicitations_permanentes['V43']), (H, sollicitations_permanentes['V34'])],
            }

            reactions_permanents = {
                (1,2):(sollicitations_permanentes['R12'],sollicitations_permanentes['R21']),
                (2,3):(sollicitations_permanentes['R23'],sollicitations_permanentes['R32']),
                (6,5):(sollicitations_permanentes['R65'],sollicitations_permanentes['R56']),
                (5,4):(sollicitations_permanentes['R54'],sollicitations_permanentes['R45']),
            }

            normaux_permanents = {
                (6,1):[(0,sollicitations_permanentes['R12']+sollicitations_permanentes['R65']),(H,sollicitations_permanentes['R12']+sollicitations_permanentes['R65'])],
                (5,2):[(0, sollicitations_permanentes['R54'] + sollicitations_permanentes['R56'] + sollicitations_permanentes['R21'] + sollicitations_permanentes['R23'] ),(H,sollicitations_permanentes['R54'] + sollicitations_permanentes['R56'] + sollicitations_permanentes['R21'] + sollicitations_permanentes['R23'])],
                (4,3):[(0,sollicitations_permanentes['R45']+sollicitations_permanentes['R32']),(H,sollicitations_permanentes['R45']+sollicitations_permanentes['R32'])],
            }
            
            charges_permanents = {
                "charges_lineiques_h":{
                    (0, True): (sollicitations_permanentes['p1'], "p1"),
                    (1, True): (sollicitations_permanentes['p1'], "p1"),
                    (0, False): (sollicitations_permanentes['p2'], "p2"),
                    (1, False): (sollicitations_permanentes['p2'], "p2"),
                },
                "charges_lineiques_v":{
                    (0,True): (sollicitations_permanentes['q1'],sollicitations_permanentes['q2'], "pt2", "pt1"),
                    (2,False): (sollicitations_permanentes['q1'],sollicitations_permanentes['q2'], "pt2", "pt1"),
                },
                "charges_ponctuelles_h":{}
            }
            
            
            sollicitations_UDL1 = calcul_sollicitations_sous_charges_UDL_2comp_1travee_chargee(et,er,ep,l,h,lr,donnees_sol_remblai["phi"],donnees_sol_remblai["hauteur"]) 
            sollicitations_UDL2 = calcul_sollicitations_sous_charges_UDL_2comp_2travees_chargees(et,er,ep,l,h,lr,donnees_sol_remblai["phi"],donnees_sol_remblai["hauteur"])
            sollicitations_UDL = {}
            for k in sollicitations_UDL1.keys():
                if k in ['M12','M16','M21','M23','M25','M32','M34','M43','M45','M54','M56','M52','M65','M61','V12','V21','V23','V32','V65','V56','V54','V45','V61','V16','V52','V25','V43','V34','Mm_pg','Mmax_pg','Mm_pd','Mmax_pd','Mm_pi','R12','R21','R23','R32','R65','R56','R54','R45','Mmax_r_t1','Mmax_r_t2','Mmax_r_t3','Mmax_r','Mmax_t_t1','Mmax_t_t2','Mmax_t_t3','Mm_r_t1','Mm_r_t2','Mm_r_t3','Mm_t_t1','Mm_t_t2','Mm_t_t3','Mmax_t']:
                    vals = [abs(sollicitations_UDL1[k]), abs(sollicitations_UDL2[k])]
                    sollicitations_UDL[k] = -max(vals) if max(vals) == abs(sollicitations_UDL1[k]) and sollicitations_UDL1[k] < 0 or max(vals) == abs(sollicitations_UDL2[k]) and sollicitations_UDL2[k] < 0 else max(vals)
            
                
            if sollicitations_UDL["Mmax_r_t1"] == sollicitations_UDL1["Mmax_r_t1"]:
                sollicitations_UDL["x_max_r_t1"] = sollicitations_UDL1["x_max_r_t1"]
            else:
                sollicitations_UDL["x_max_r_t1"] = sollicitations_UDL2["x_max_r_t1"]
                
            if sollicitations_UDL["Mmax_r_t2"] == sollicitations_UDL1["Mmax_r_t2"]:
                sollicitations_UDL["x_max_r_t2"] = sollicitations_UDL1["x_max_r_t2"]
            else:
                sollicitations_UDL["x_max_r_t2"] = sollicitations_UDL2["x_max_r_t2"]
                
            if sollicitations_UDL["Mmax_t_t1"] == sollicitations_UDL1["Mmax_t_t1"]:
                sollicitations_UDL["x_max_t_t1"] = sollicitations_UDL1["x_max_t_t1"]
            else:
                sollicitations_UDL["x_max_t_t1"] = sollicitations_UDL2["x_max_t_t1"]
                
            if sollicitations_UDL["Mmax_t_t2"] == sollicitations_UDL1["Mmax_t_t2"]:
                sollicitations_UDL["x_max_t_t2"] = sollicitations_UDL1["x_max_t_t2"]
            else:
                sollicitations_UDL["x_max_t_t2"] = sollicitations_UDL2["x_max_t_t2"]
                
            if sollicitations_UDL["Mmax_pg"] == sollicitations_UDL1["Mmax_pg"]:
                sollicitations_UDL["x_max_pg"] = sollicitations_UDL1["x_max_pg"]
            else:
                sollicitations_UDL["x_max_pg"] = sollicitations_UDL2["x_max_pg"]
                
            if sollicitations_UDL["Mmax_pd"] == sollicitations_UDL1["Mmax_pd"]:
                sollicitations_UDL["x_max_pd"] = sollicitations_UDL1["x_max_pd"]
            else:
                sollicitations_UDL["x_max_pd"] = sollicitations_UDL2["x_max_pd"]
                
                
            moments_UDL = {
                (1, 2): {"type": "line", "valeurs":(sollicitations_UDL["M12"], sollicitations_UDL["Mmax_t_t1"],sollicitations_UDL["M21"]), "positions": [sollicitations_UDL["x_max_t_t1"]]},
                (2, 3): {"type": "line", "valeurs":(sollicitations_UDL["M23"], sollicitations_UDL["Mmax_t_t2"],sollicitations_UDL["M32"]), "positions": [sollicitations_UDL["x_max_t_t1"]]},
                (6, 5): {"type": "line", "valeurs":(sollicitations_UDL["M65"], sollicitations_UDL["Mmax_r_t1"],sollicitations_UDL["M56"]), "positions": [sollicitations_UDL["x_max_r_t1"]]},
                (5, 4): {"type": "line", "valeurs":(sollicitations_UDL["M54"], sollicitations_UDL["Mmax_r_t2"],sollicitations_UDL["M45"]), "positions": [sollicitations_UDL["x_max_r_t1"]]},
                (6, 1): {"type": "line", "valeurs":(sollicitations_UDL["M61"], sollicitations_UDL["Mmax_pg"],sollicitations_UDL["M16"]), "positions": [sollicitations_UDL["x_max_pg"]]},
                (5, 2): {"type": "line", "valeurs":(sollicitations_UDL["M52"], sollicitations_UDL["Mm_pi"],sollicitations_UDL["M25"])},
                (4, 3): {"type": "line", "valeurs":(sollicitations_UDL["M43"], sollicitations_UDL["Mmax_pd"],sollicitations_UDL["M34"]), "positions": [sollicitations_UDL["x_max_pd"]]}
            } 
            
            tranchants_UDL = {
                (1, 2): [(0, sollicitations_UDL['V12']), (L/2, 0), (L, sollicitations_UDL['V21'])],
                (2, 3): [(0, sollicitations_UDL['V23']), (L/2, 0), (L, sollicitations_UDL['V32'])],
                (6, 5): [(0, sollicitations_UDL['V65']), (L/2, 0), (L, sollicitations_UDL['V56'])],
                (5, 4): [(0, sollicitations_UDL['V54']), (L/2, 0), (L, sollicitations_UDL['V45'])],
                (6, 1): [(0, sollicitations_UDL['V61']), (H, sollicitations_UDL['V16'])],
                (5, 2): [(0, sollicitations_UDL['V52']), (H, sollicitations_UDL['V25'])],
                (4, 3): [(0, sollicitations_UDL['V43']), (H, sollicitations_UDL['V34'])],
            }

            reactions_UDL = {
                (1,2):(sollicitations_UDL['R12'],sollicitations_UDL['R21']),
                (2,3):(sollicitations_UDL['R23'],sollicitations_UDL['R32']),
                (6,5):(sollicitations_UDL['R65'],sollicitations_UDL['R56']),
                (5,4):(sollicitations_UDL['R54'],sollicitations_UDL['R45']),
            }

            normaux_UDL = {
                (6,1):[(0,sollicitations_UDL['R12']+sollicitations_UDL['R65']),(H,sollicitations_UDL['R12']+sollicitations_UDL['R65'])],
                (5,2):[(0, sollicitations_UDL['R54'] + sollicitations_UDL['R56'] + sollicitations_UDL['R21'] + sollicitations_UDL['R23'] ),(H,sollicitations_UDL['R54'] + sollicitations_UDL['R56'] + sollicitations_UDL['R21'] + sollicitations_UDL['R23'])],
                (4,3):[(0,sollicitations_UDL['R45']+sollicitations_UDL['R32']),(H,sollicitations_UDL['R45']+sollicitations_UDL['R32'])],
            }
            charges_lineiques_UDL = {}
            if sollicitations_UDL['Mmax_t'] == sollicitations_UDL1['Mmax_t'] :
                charges_lineiques_UDL = {
                    (0, True): (sollicitations_UDL1['p1'], "p1"),
                    (0, False): (sollicitations_UDL1['p2'], "p2"),
                    (1, False): (sollicitations_UDL1['p2'], "p2"),
                }
            else:
                charges_lineiques_UDL = {
                    (0, True): (sollicitations_UDL2['p1'], "p1"),
                    (1, True): (sollicitations_UDL2['p1'], "p1"),
                    (0, False): (sollicitations_UDL2['p2'], "p2"),
                    (1, False): (sollicitations_UDL2['p2'], "p2"),
                }
                
            charges_UDL = {
                "charges_lineiques_h":charges_lineiques_UDL,
                "charges_lineiques_v":{
                    (0,True): (sollicitations_UDL1['q1'],sollicitations_UDL1['q2'], "q1", "q2"),
                    (2,False): (sollicitations_UDL1['q1'],sollicitations_UDL1['q2'], "q1", "q2"),
                },
                "charges_ponctuelles_h":{}
            }
            
            sollicitations_TS_repartie = calcul_sollicitations_sous_charges_TS_2comp_repartie(et,er,ep,l,h,lr,donnees_sol_remblai["phi"],donnees_sol_remblai["hauteur"])
            sollicitations_TS_max_travee = calcul_sollicitations_max_sous_charge_TS_2comp(et,er,ep,l,h,lr,donnees_sol_remblai["phi"],donnees_sol_remblai["hauteur"])
            sollicitations_TS_reaction_max_appui_extreme = calcul_sollicitations_sous_charge_TS_2comp_avec_reaction_max_en_appui_extreme(et,er,ep,l,h,lr,donnees_sol_remblai["phi"],donnees_sol_remblai["hauteur"])
            sollicitations_TS_reaction_max_appui_central = calcul_sollicitations_sous_charge_TS_2comp_avec_reaction_max_en_appui_central(et,er,ep,l,h,lr,donnees_sol_remblai["phi"],donnees_sol_remblai["hauteur"])
            sollicitations_TS = {}
            for k in sollicitations_TS_max_travee.keys():
                if k in ['M12','M16','M21','M23','M25','M32','M34','M43','M45','M54','M56','M52','M65','M61','V12','V21','V23','V32','V65','V56','V54','V45','V61','V16','V52','V25','V43','V34','Mm_pg','Mmax_pg','Mm_pd','Mmax_pd','Mm_pi','R12','R21','R23','R32','R65','R56','R54','R45','Mmax_r_t1','Mmax_r_t2','Mmax_r_t3','Mmax_r','Mmax_t_t1','Mmax_t_t2','Mmax_t_t3','Mm_r_t1','Mm_r_t2','Mm_r_t3','Mm_t_t1','Mm_t_t2','Mm_t_t3','Mmax_t']:
                    vals = [abs(sollicitations_TS_max_travee[k]), abs(sollicitations_TS_reaction_max_appui_central[k]), abs(sollicitations_TS_reaction_max_appui_extreme[k])]
                    sollicitations_TS[k] = -max(vals) if max(vals) == abs(sollicitations_TS_max_travee[k]) and sollicitations_TS_max_travee[k] < 0 or max(vals) == abs(sollicitations_TS_reaction_max_appui_central[k]) and sollicitations_TS_reaction_max_appui_central[k] < 0 or max(vals) == abs(sollicitations_TS_reaction_max_appui_extreme[k]) and sollicitations_TS_reaction_max_appui_extreme[k] < 0 else max(vals)
            # sollicitations_TS = calcul_sollicitations_max_sous_charge_TS_2comp(et,er,ep,l,h,lr,donnees_sol_remblai["phi"],donnees_sol_remblai["hauteur"])
            if sollicitations_TS["Mmax_r_t1"] == sollicitations_TS_max_travee["Mmax_r_t1"]:
                sollicitations_TS["x_max_r_t1"] = sollicitations_TS_max_travee["x_max_r_t1"]
            elif sollicitations_TS["Mmax_r_t1"] == sollicitations_TS_reaction_max_appui_central["Mmax_r_t1"]:
                sollicitations_TS["x_max_r_t1"] = sollicitations_TS_reaction_max_appui_central["x_max_r_t1"]
            else:
                sollicitations_TS["x_max_r_t1"] = sollicitations_TS_reaction_max_appui_extreme["x_max_r_t1"]
            
            if sollicitations_TS["Mmax_r_t2"] == sollicitations_TS_max_travee["Mmax_r_t2"]:
                sollicitations_TS["x_max_r_t2"] = sollicitations_TS_max_travee["x_max_r_t2"]
            elif sollicitations_TS["Mmax_r_t2"] == sollicitations_TS_reaction_max_appui_central["Mmax_r_t2"]:
                sollicitations_TS["x_max_r_t2"] = sollicitations_TS_reaction_max_appui_central["x_max_r_t2"]
            else:
                sollicitations_TS["x_max_r_t2"] = sollicitations_TS_reaction_max_appui_extreme["x_max_r_t2"]
            
            
            if sollicitations_TS["Mmax_t_t2"] == sollicitations_TS_max_travee["Mmax_t_t2"]:
                sollicitations_TS["x_max_t_t2"] = sollicitations_TS_max_travee["x_max_t_t2"]
            elif sollicitations_TS["Mmax_t_t2"] == sollicitations_TS_reaction_max_appui_central["Mmax_t_t2"]:
                sollicitations_TS["x_max_t_t2"] = sollicitations_TS_reaction_max_appui_central["x_max_t_t2"]
            else:
                sollicitations_TS["x_max_t_t2"] = sollicitations_TS_reaction_max_appui_extreme["x_max_t_t2"]
            
            sollicitations_TS["x_max_t_t1"] = sollicitations_TS_max_travee["x_max_t_t1"]
            
            
            if sollicitations_TS["Mmax_pg"] == sollicitations_TS_max_travee["Mmax_pg"]:
                sollicitations_TS["x_max_pg"] = sollicitations_TS_max_travee["x_max_pg"]
            elif sollicitations_TS["Mmax_pg"] == sollicitations_TS_reaction_max_appui_central["Mmax_pg"]:
                sollicitations_TS["x_max_pg"] = sollicitations_TS_reaction_max_appui_central["x_max_pg"]
            else:
                sollicitations_TS["x_max_pg"] = sollicitations_TS_reaction_max_appui_extreme["x_max_pg"]
            
            if sollicitations_TS["Mmax_pd"] == sollicitations_TS_max_travee["Mmax_pd"]:
                sollicitations_TS["x_max_pd"] = sollicitations_TS_max_travee["x_max_pd"]
            elif sollicitations_TS["Mmax_pd"] == sollicitations_TS_reaction_max_appui_central["Mmax_pd"]:
                sollicitations_TS["x_max_pd"] = sollicitations_TS_reaction_max_appui_central["x_max_pd"]
            else:
                sollicitations_TS["x_max_pd"] = sollicitations_TS_reaction_max_appui_extreme["x_max_pd"]
            
            sollicitations_TS['M12'] = sollicitations_TS_repartie['M12']
            sollicitations_TS['M23'] = sollicitations_TS_repartie['M23']
            sollicitations_TS['M65'] = sollicitations_TS_repartie['M65']
            sollicitations_TS['M54'] = sollicitations_TS_repartie['M54']
            sollicitations_TS['Mmax_r_t1'] = sollicitations_TS_repartie['Mmax_r_t1']
            sollicitations_TS['Mmax_r_t2'] = sollicitations_TS_repartie['Mmax_r_t2']
            sollicitations_TS['Mmax_t_t1'] = sollicitations_TS_repartie['Mmax_t_t1']
            sollicitations_TS['Mmax_t_t2'] = sollicitations_TS_repartie['Mmax_t_t2']
            sollicitations_TS['a'] = sollicitations_TS_max_travee['a']
            sollicitations_TS['Vi1'] = sollicitations_TS_max_travee['Vi1']
            sollicitations_TS['Vi2'] = sollicitations_TS_max_travee['Vi2']
            sollicitations_TS['p1'] = sollicitations_TS_repartie['p1']
            sollicitations_TS['p2'] = sollicitations_TS_repartie['p2']
            # sollicitations_TS['p1'] = sollicitations_TS_max_travee['p1']
            # sollicitations_TS['p2'] = sollicitations_TS_max_travee['p2']
            sollicitations_TS['q1'] = sollicitations_TS_max_travee['q1']
            sollicitations_TS['q2'] = sollicitations_TS_max_travee['q2']
            
            moments_TS = {
                (1, 2): {"type": "line", "valeurs":(sollicitations_TS["M12"], sollicitations_TS["Mmax_t_t1"],sollicitations_TS["M21"]), "positions": [sollicitations_TS["x_max_t_t1"]]},
                (2, 3): {"type": "line", "valeurs":(sollicitations_TS["M23"], sollicitations_TS["Mmax_t_t2"],sollicitations_TS["M32"]), "positions": [sollicitations_TS["x_max_t_t2"]]},
                (6, 5): {"type": "line", "valeurs":(sollicitations_TS["M65"], sollicitations_TS["Mmax_r_t1"],sollicitations_TS["M56"]), "positions": [sollicitations_TS["x_max_r_t1"]]},
                (5, 4): {"type": "line", "valeurs":(sollicitations_TS["M54"], sollicitations_TS["Mmax_r_t2"],sollicitations_TS["M45"]), "positions": [sollicitations_TS["x_max_r_t2"]]},
                (6, 1): {"type": "line", "valeurs":(sollicitations_TS["M61"], sollicitations_TS["Mmax_pg"],sollicitations_TS["M16"]), "positions": [sollicitations_TS["x_max_pg"]]},
                (5, 2): {"type": "poly", "valeurs":(sollicitations_TS["M52"], sollicitations_TS["Mm_pi"],sollicitations_TS["M25"])},
                (4, 3): {"type": "line", "valeurs":(sollicitations_TS["M43"], sollicitations_TS["Mmax_pd"],sollicitations_TS["M34"]), "positions": [sollicitations_TS["x_max_pd"]]}
            } 
            
            tranchants_TS_tablier = {}
            charges_ponctuelles_TS = {}
            a = sollicitations_TS['a']
            b = 1.2
            if a + b <= L:
                tranchants_TS_tablier = {
                    (1, 2): [(0, sollicitations_TS['V12']), (a, sollicitations_TS['Vi1']), (a+b, sollicitations_TS['Vi2']), (L, sollicitations_TS['V12'])],
                    (2, 3): [(0, sollicitations_TS['V23']),  (L, sollicitations_TS['V32'])],
                }
                charges_ponctuelles_TS = {
                    (0, True): [(a, sollicitations_TS['p1'], "TS"),(a+b, sollicitations_TS['p1'], "TS")]
                }
            elif a + b > L and a < L:
                tranchants_TS_tablier = {
                    (1, 2): [(0, sollicitations_TS['V12']), (a, sollicitations_TS['Vi1']), (L, sollicitations_TS['V12'])],
                    (2, 3): [(0, sollicitations_TS['V23']), (a+b-L, sollicitations_TS['Vi2']), (L, sollicitations_TS['V32'])],
                }
                charges_ponctuelles_TS = {
                    (0, True): [(a, sollicitations_TS['p1'], "TS")],
                    (1, True): [(a+b-L, sollicitations_TS['p1'], "TS")],
                }
            elif a + b > L and a > L:
                tranchants_TS_tablier = {
                    (1, 2): [(0, sollicitations_TS['V12']),  (L, sollicitations_TS['V21'])],
                    (2, 3): [(0, sollicitations_TS['V23']), (a-L, sollicitations_TS['Vi1']), (a+b-L, sollicitations_TS['Vi2']), (L, sollicitations_TS['V32'])],
                }
                charges_ponctuelles_TS = {
                    (1, True): [(a-L, sollicitations_TS['p1'], "TS"),(a+b-L, sollicitations_TS['p1'], "TS")]
                }
            tranchants_TS = {
                (1, 2): tranchants_TS_tablier[(1, 2)],
                (2, 3): tranchants_TS_tablier[(2, 3)],
                (6, 5): [(0, sollicitations_TS['V65']), (L/2, 0), (L, sollicitations_TS['V56'])],
                (5, 4): [(0, sollicitations_TS['V54']), (L/2, 0), (L, sollicitations_TS['V45'])],
                (6, 1): [(0, sollicitations_TS['V61']), (H, sollicitations_TS['V16'])],
                (5, 2): [(0, sollicitations_TS['V52']), (H, sollicitations_TS['V25'])],
                (4, 3): [(0, sollicitations_TS['V43']), (H, sollicitations_TS['V34'])],
            }

            reactions_TS = {
                (1,2):(sollicitations_TS['R12'],sollicitations_TS['R21']),
                (2,3):(sollicitations_TS['R23'],sollicitations_TS['R32']),
                (6,5):(sollicitations_TS['R65'],sollicitations_TS['R56']),
                (5,4):(sollicitations_TS['R54'],sollicitations_TS['R45']),
            }

            normaux_TS = {
                (6,1):[(0,sollicitations_TS['R12']+sollicitations_TS['R65']),(H,sollicitations_TS['R12']+sollicitations_TS['R65'])],
                (5,2):[(0, sollicitations_TS['R54'] + sollicitations_TS['R56'] + sollicitations_TS['R21'] + sollicitations_TS['R23'] ),(H,sollicitations_TS['R54'] + sollicitations_TS['R56'] + sollicitations_TS['R21'] + sollicitations_TS['R23'])],
                (4,3):[(0,sollicitations_TS['R45']+sollicitations_TS['R32']),(H,sollicitations_TS['R45']+sollicitations_TS['R32'])],
            }
            
            
            charges_TS = {
                "charges_lineiques_h":{
                    (0, False): (sollicitations_TS['p2'], "p2"),
                    (1, False): (sollicitations_TS['p2'], "p2"),
                },
                "charges_lineiques_v":{
                    (0,True): (sollicitations_TS['q1'],sollicitations_TS['q2'], "q1", "q2"),
                    (2,False): (sollicitations_TS['q1'],sollicitations_TS['q2'], "q1", "q2"),
                },
                "charges_ponctuelles_h":charges_ponctuelles_TS
            }
            
            moments_ELU = {
                (1,2): {"type": "poly", "valeurs":(round(1.35*(sollicitations_permanentes["M12"] + (sollicitations_TS["M12"] + sollicitations_UDL["M12"])),2), round(1.35*(sollicitations_permanentes["Mmax_t_t1"] + sollicitations_UDL["Mmax_t_t1"] + sollicitations_TS["Mmax_t_t1"]),2),round(1.35*(sollicitations_permanentes["M21"] + sollicitations_UDL["M21"] + sollicitations_TS["M21"]),2))},
                (2,3): {"type": "poly", "valeurs":(round(1.35*(sollicitations_permanentes["M23"] + (sollicitations_TS["M23"] + sollicitations_UDL["M23"])),2), round(1.35*(sollicitations_permanentes["Mmax_t_t2"] + sollicitations_UDL["Mmax_t_t2"] + sollicitations_TS["Mmax_t_t2"]),2),round(1.35*(sollicitations_permanentes["M32"] + sollicitations_UDL["M32"] + sollicitations_TS["M32"]),2))},
                (6,5): {"type": "poly", "valeurs":(round(1.35*(sollicitations_permanentes["M65"] + (sollicitations_TS["M65"] + sollicitations_UDL["M65"])),2), round(1.35*(sollicitations_permanentes["Mmax_r_t1"] + sollicitations_UDL["Mmax_r_t1"] + sollicitations_TS["Mmax_r_t1"]),2),round(1.35*(sollicitations_permanentes["M56"] + sollicitations_UDL["M56"] + sollicitations_TS["M56"]),2))},
                (5,4): {"type": "poly", "valeurs":(round(1.35*(sollicitations_permanentes["M54"] + (sollicitations_TS["M54"] + sollicitations_UDL["M54"])),2), round(1.35*(sollicitations_permanentes["Mmax_r_t2"] + sollicitations_UDL["Mmax_r_t2"] + sollicitations_TS["Mmax_r_t2"]),2),round(1.35*(sollicitations_permanentes["M45"] + sollicitations_UDL["M45"] + sollicitations_TS["M45"]),2))},
                
                (6,1): {"type": "poly", "valeurs":(round(1.35*(sollicitations_permanentes["M61"] + (sollicitations_TS["M61"] + sollicitations_UDL["M61"])),2), round(1.35*(sollicitations_permanentes["Mmax_pg"] + sollicitations_UDL["Mmax_pg"] + sollicitations_TS["Mmax_pg"]),2),round(1.35*(sollicitations_permanentes["M16"] + sollicitations_UDL["M16"] + sollicitations_TS["M16"]),2))},
                (5,2): {"type": "poly", "valeurs":(round(1.35*(sollicitations_permanentes["M52"] + (sollicitations_TS["M52"] + sollicitations_UDL["M52"])),2), round(1.35*(sollicitations_permanentes["Mm_pi"] + sollicitations_UDL["Mm_pi"] + sollicitations_TS["Mm_pi"]),2),round(1.35*(sollicitations_permanentes["M25"] + sollicitations_UDL["M25"] + sollicitations_TS["M25"]),2))},
                (4,3): {"type": "poly", "valeurs":(round(1.35*(sollicitations_permanentes["M43"] + (sollicitations_TS["M43"] + sollicitations_UDL["M43"])),2), round(1.35*(sollicitations_permanentes["Mmax_pd"] + sollicitations_UDL["Mmax_pd"] + sollicitations_TS["Mmax_pd"]),2),round(1.35*(sollicitations_permanentes["M34"] + sollicitations_UDL["M34"] + sollicitations_TS["M34"]),2))},
            } 
            moments_ELS = {
                (1,2): {"type": "poly", "valeurs":(round(1.0*(sollicitations_permanentes["M12"] + (sollicitations_TS["M12"] + sollicitations_UDL["M12"])),2), round(1.0*(sollicitations_permanentes["Mmax_t_t1"] + sollicitations_UDL["Mmax_t_t1"] + sollicitations_TS["Mmax_t_t1"]),2),round(1.0*(sollicitations_permanentes["M21"] + sollicitations_UDL["M21"] + sollicitations_TS["M21"]),2))},
                (2,3): {"type": "poly", "valeurs":(round(1.0*(sollicitations_permanentes["M23"] + (sollicitations_TS["M23"] + sollicitations_UDL["M23"])),2), round(1.0*(sollicitations_permanentes["Mmax_t_t2"] + sollicitations_UDL["Mmax_t_t2"] + sollicitations_TS["Mmax_t_t2"]),2),round(1.0*(sollicitations_permanentes["M32"] + sollicitations_UDL["M32"] + sollicitations_TS["M32"]),2))},
                (6,5): {"type": "poly", "valeurs":(round(1.0*(sollicitations_permanentes["M65"] + (sollicitations_TS["M65"] + sollicitations_UDL["M65"])),2), round(1.0*(sollicitations_permanentes["Mmax_r_t1"] + sollicitations_UDL["Mmax_r_t1"] + sollicitations_TS["Mmax_r_t1"]),2),round(1.0*(sollicitations_permanentes["M56"] + sollicitations_UDL["M56"] + sollicitations_TS["M56"]),2))},
                (5,4): {"type": "poly", "valeurs":(round(1.0*(sollicitations_permanentes["M54"] + (sollicitations_TS["M54"] + sollicitations_UDL["M54"])),2), round(1.0*(sollicitations_permanentes["Mmax_r_t2"] + sollicitations_UDL["Mmax_r_t2"] + sollicitations_TS["Mmax_r_t2"]),2),round(1.0*(sollicitations_permanentes["M45"] + sollicitations_UDL["M45"] + sollicitations_TS["M45"]),2))},
                
                (6,1): {"type": "poly", "valeurs":(round(1.35*(sollicitations_permanentes["M61"] + (sollicitations_TS["M61"] + sollicitations_UDL["M61"])),2), round(1.0*(sollicitations_permanentes["Mmax_pg"] + sollicitations_UDL["Mmax_pg"] + sollicitations_TS["Mmax_pg"]),2),round(1.0*(sollicitations_permanentes["M16"] + sollicitations_UDL["M16"] + sollicitations_TS["M16"]),2))},
                (5,2): {"type": "poly", "valeurs":(round(1.0*(sollicitations_permanentes["M52"] + (sollicitations_TS["M52"] + sollicitations_UDL["M52"])),2), round(1.0*(sollicitations_permanentes["Mm_pi"] + sollicitations_UDL["Mm_pi"] + sollicitations_TS["Mm_pi"]),2),round(1.0*(sollicitations_permanentes["M25"] + sollicitations_UDL["M25"] + sollicitations_TS["M25"]),2))},
                (4,3): {"type": "poly", "valeurs":(round(1.0*(sollicitations_permanentes["M43"] + (sollicitations_TS["M43"] + sollicitations_UDL["M43"])),2), round(1.0*(sollicitations_permanentes["Mmax_pd"] + sollicitations_UDL["Mmax_pd"] + sollicitations_TS["Mmax_pd"]),2),round(1.0*(sollicitations_permanentes["M34"] + sollicitations_UDL["M34"] + sollicitations_TS["M34"]),2))},
            } 
            
            tranchants_ELU_tablier = {
                (1,2):[
                    (0, round(1.35*(sollicitations_permanentes["V12"] + sollicitations_UDL["V12"] + sollicitations_TS['V12']),2)), 
                    (sollicitations_TS['a'], round(1.35*(sollicitations_TS['Vi1']),2)), 
                    (sollicitations_TS['a']+1.2, round(1.35*(sollicitations_TS['Vi2']),2)), 
                    (L, round(1.35*(sollicitations_permanentes["V21"] + sollicitations_UDL["V21"] + sollicitations_TS['V21']),2))
                ],
                (2,3):[
                    (0, round(1.35*(sollicitations_permanentes["V23"] + sollicitations_UDL["V23"] + sollicitations_TS['V23']),2)), 
                    (L, round(1.35*(sollicitations_permanentes["V32"] + sollicitations_UDL["V32"] + sollicitations_TS['V32']),2))    
                ],
            }
                
            tranchants_ELS_tablier = {
                (1,2):[
                    (0, round(1.0*(sollicitations_permanentes["V12"] + sollicitations_UDL["V12"] + sollicitations_TS['V12']),2)), 
                    (sollicitations_TS['a'], round(1.0*(sollicitations_TS['Vi1']),2)), 
                    (sollicitations_TS['a']+1.2, round(1.0*(sollicitations_TS['Vi2']),2)), 
                    (L, round(1.0*(sollicitations_permanentes["V21"] + sollicitations_UDL["V21"] + sollicitations_TS['V21']),2))
                ],
                (2,3):[
                    (0, round(1.0*(sollicitations_permanentes["V23"] + sollicitations_UDL["V23"] + sollicitations_TS['V23']),2)), 
                    (L, round(1.0*(sollicitations_permanentes["V32"] + sollicitations_UDL["V32"] + sollicitations_TS['V32']),2))    
                ],
            }
                
            
            
            tranchants_ELU = {
                (1, 2): tranchants_ELU_tablier[(1,2)],
                (2,3): tranchants_ELU_tablier[(2,3)],
                (6,5):[(0, round(1.35*(sollicitations_permanentes['V65'] + sollicitations_UDL['V65'] + sollicitations_TS['V65']),2)), (L/2, 0), (L, round(1.35*(sollicitations_permanentes['V56'] + sollicitations_UDL['V56'] + sollicitations_TS['V56']),2))],
                (5,4):[(0, round(1.35*(sollicitations_permanentes['V54'] + sollicitations_UDL['V54'] + sollicitations_TS['V54']),2)), (L/2, 0), (L, round(1.35*(sollicitations_permanentes['V45'] + sollicitations_UDL['V45'] + sollicitations_TS['V45']),2))],
                (6,1): [(0, round(1.35*(sollicitations_permanentes['V61'] + sollicitations_UDL['V61'] + sollicitations_TS['V61']),2)), (H, round(1.35*(sollicitations_permanentes['V16'] + sollicitations_UDL['V16'] + sollicitations_TS['V16']),2))],
                (5, 2): [(0, round(1.35*(sollicitations_permanentes['V52'] + sollicitations_UDL['V52'] + sollicitations_TS['V52']),2)), (H, round(1.35*(sollicitations_permanentes['V25'] + sollicitations_UDL['V25'] + sollicitations_TS['V25']),2))],
                (4,3): [(0, round(1.35*(sollicitations_permanentes['V43'] + sollicitations_UDL['V43'] + sollicitations_TS['V43']),2)), (H, round(1.35*(sollicitations_permanentes['V34'] + sollicitations_UDL['V34'] + sollicitations_TS['V34']),2))]
            }
            
            # reactions_ELU = {
            #     (1,2):(round(1.35*(sollicitations_permanentes['R12'] + sollicitations_UDL['R12'] + sollicitations_TS['R12']),2),round(1.35*(sollicitations_permanentes['R21'] + sollicitations_UDL['R21'] + sollicitations_TS['R21']),2)),
            #     (4,3):(round(1.35*(sollicitations_permanentes['R43'] + sollicitations_UDL['R43'] + sollicitations_TS['R43']),2),round(1.35*(sollicitations_permanentes['R34'] + sollicitations_UDL['R34'] + sollicitations_TS['R34']),2)),
            # }
            
            normaux_ELU = {
                (6,1):[(0, round(1.35*(sollicitations_permanentes['R65'] + sollicitations_UDL['R65'] + sollicitations_TS['R65'] + sollicitations_permanentes['R12']  + sollicitations_UDL['R12'] + sollicitations_TS['R12']),2)),(H, round(1.35*(sollicitations_permanentes['R12']  + sollicitations_UDL['R12'] + sollicitations_TS['R12'] + sollicitations_permanentes['R65'] + sollicitations_UDL['R65'] + sollicitations_TS['R65']),2))],
                (5,2):[
                    (0, round(1.35*(sollicitations_permanentes['R54']  + sollicitations_UDL['R54'] + sollicitations_TS['R54']+ sollicitations_permanentes['R56']  + sollicitations_UDL['R56'] + sollicitations_TS['R56']+ sollicitations_permanentes['R21'] + sollicitations_UDL['R21'] + sollicitations_TS['R21']+ sollicitations_permanentes['R23'] + sollicitations_UDL['R23'] + sollicitations_TS['R23']),2)),
                    (H, round(1.35*(sollicitations_permanentes['R54']  + sollicitations_UDL['R54'] + sollicitations_TS['R54']+ sollicitations_permanentes['R56']  + sollicitations_UDL['R56'] + sollicitations_TS['R56']+ sollicitations_permanentes['R21'] + sollicitations_UDL['R21'] + sollicitations_TS['R21']+ sollicitations_permanentes['R23'] + sollicitations_UDL['R23'] + sollicitations_TS['R23']),2))
                ],
                (4,3):[(0, round(1.35*(sollicitations_permanentes['R45']  + sollicitations_UDL['R45'] + sollicitations_TS['R45']+ sollicitations_permanentes['R32'] + sollicitations_UDL['R32'] + sollicitations_TS['R32']),2)),(H, round(1.35*(sollicitations_permanentes['R45'] + sollicitations_UDL['R45'] + sollicitations_TS['R45']+ sollicitations_permanentes['R32']  + sollicitations_UDL['R32'] + sollicitations_TS['R32']),2))],
            }  
            tranchants_ELS = {
                (1, 2): tranchants_ELS_tablier[(1,2)],
                (2,3): tranchants_ELS_tablier[(2,3)],
                (6,5):[(0, round(1.0*(sollicitations_permanentes['V65'] + sollicitations_UDL['V65'] + sollicitations_TS['V65']),2)), (L/2, 0), (L, round(1.0*(sollicitations_permanentes['V56'] + sollicitations_UDL['V56'] + sollicitations_TS['V56']),2))],
                (5,4):[(0, round(1.0*(sollicitations_permanentes['V54'] + sollicitations_UDL['V54'] + sollicitations_TS['V54']),2)), (L/2, 0), (L, round(1.0*(sollicitations_permanentes['V45'] + sollicitations_UDL['V45'] + sollicitations_TS['V45']),2))],
                (6,1): [(0, round(1.0*(sollicitations_permanentes['V61'] + sollicitations_UDL['V61'] + sollicitations_TS['V61']),2)), (H, round(1.0*(sollicitations_permanentes['V16'] + sollicitations_UDL['V16'] + sollicitations_TS['V16']),2))],
                (5, 2): [(0, round(1.0*(sollicitations_permanentes['V52'] + sollicitations_UDL['V52'] + sollicitations_TS['V52']),2)), (H, round(1.0*(sollicitations_permanentes['V25'] + sollicitations_UDL['V25'] + sollicitations_TS['V25']),2))],
                (4,3): [(0, round(1.0*(sollicitations_permanentes['V43'] + sollicitations_UDL['V43'] + sollicitations_TS['V43']),2)), (H, round(1.0*(sollicitations_permanentes['V34'] + sollicitations_UDL['V34'] + sollicitations_TS['V34']),2))]
            }
            
            # reactions_ELs = {
            #     (1,2):(round(1.0*(sollicitations_permanentes['R12'] + sollicitations_UDL['R12'] + sollicitations_TS['R12']),2),round(1.0*(sollicitations_permanentes['R21'] + sollicitations_UDL['R21'] + sollicitations_TS['R21']),2)),
            #     (4,3):(round(1.0*(sollicitations_permanentes['R43'] + sollicitations_UDL['R43'] + sollicitations_TS['R43']),2),round(1.0*(sollicitations_permanentes['R34'] + sollicitations_UDL['R34'] + sollicitations_TS['R34']),2)),
            # }
            
            normaux_ELS = {
                (6,1):[(0, round(1.0*(sollicitations_permanentes['R65'] + sollicitations_UDL['R65'] + sollicitations_TS['R65'] + sollicitations_permanentes['R12']  + sollicitations_UDL['R12'] + sollicitations_TS['R12']),2)),(H, round(1.0*(sollicitations_permanentes['R12']  + sollicitations_UDL['R12'] + sollicitations_TS['R12'] + sollicitations_permanentes['R65'] + sollicitations_UDL['R65'] + sollicitations_TS['R65']),2))],
                (5,2):[
                    (0, round(1.0*(sollicitations_permanentes['R54']  + sollicitations_UDL['R54'] + sollicitations_TS['R54']+ sollicitations_permanentes['R56']  + sollicitations_UDL['R56'] + sollicitations_TS['R56']+ sollicitations_permanentes['R21'] + sollicitations_UDL['R21'] + sollicitations_TS['R21']+ sollicitations_permanentes['R23'] + sollicitations_UDL['R23'] + sollicitations_TS['R23']),2)),
                    (H, round(1.0*(sollicitations_permanentes['R54']  + sollicitations_UDL['R54'] + sollicitations_TS['R54']+ sollicitations_permanentes['R56']  + sollicitations_UDL['R56'] + sollicitations_TS['R56']+ sollicitations_permanentes['R21'] + sollicitations_UDL['R21'] + sollicitations_TS['R21']+ sollicitations_permanentes['R23'] + sollicitations_UDL['R23'] + sollicitations_TS['R23']),2))
                ],
                (4,3):[(0, round(1.0*(sollicitations_permanentes['R45']  + sollicitations_UDL['R45'] + sollicitations_TS['R45']+ sollicitations_permanentes['R32'] + sollicitations_UDL['R32'] + sollicitations_TS['R32']),2)),(H, round(1.0*(sollicitations_permanentes['R45'] + sollicitations_UDL['R45'] + sollicitations_TS['R45']+ sollicitations_permanentes['R32']  + sollicitations_UDL['R32'] + sollicitations_TS['R32']),2))],
            }  
            

            return{
                "Comb. ELU":{
                    "moments": moments_ELU,
                    "efforts_tranchants": tranchants_ELU,
                    "effort_normaux": normaux_ELU,
                    # "reactions": reactions_ELU
                },
                "Comb. ELS":{
                    "moments": moments_ELS,
                    "efforts_tranchants": tranchants_ELS,
                    "effort_normaux": normaux_ELS,
                    # "reactions": reactions_ELS
                },
                "Charges UDL":{
                    "charges": charges_UDL,
                    "moments": moments_UDL,
                    "efforts_tranchants": tranchants_UDL,
                    "effort_normaux": normaux_UDL,
                    "reactions": reactions_UDL
                },
                "Charges permanentes":{
                    "charges": charges_permanents,
                    "moments": moments_permanents,
                    "efforts_tranchants": tranchants_permanents,
                    "effort_normaux": normaux_permanents,
                    "reactions": reactions_permanents
                },
                "Charges TS":{
                    "charges": charges_TS,
                    "moments": moments_TS,
                    "efforts_tranchants": tranchants_TS,
                    "effort_normaux": normaux_TS,
                    "reactions": reactions_TS
                }
            }

if __name__ == "__main__":            
    res = bilans_2comp(et=0.2, er=0.2, ep=0.2, l=2.5, h=2, lr=7.5, donnees_sol_remblai={
        "phi":20,
        "hauteur":1.5,
        "gamma":18,
        "type_sol":"Sable lâche"
    })