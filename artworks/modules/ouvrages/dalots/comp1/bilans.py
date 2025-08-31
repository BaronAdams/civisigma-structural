from pathlib import Path
import sys
# current_dir = Path(__file__).parent
# sys.path.append(str(current_dir.parent))
from artworks.modules.ouvrages.dalots.comp1.sollicitations import *

def bilans_1comp(et,er,ep,l,h,lr,donnees_sol_remblai):
            L = l + ep
            H = h + et/2 + er/2
            sollicitations_permanentes = calcul_sollicitations_sous_charges_permanentes_1comp(et,er,ep,l,h,donnees_sol_remblai) 
            moments_permanents = {
                (1, 2): {"type": "line", "valeurs":(sollicitations_permanentes["M12"], sollicitations_permanentes["Mmax_t"],sollicitations_permanentes["M21"]), "positions": [sollicitations_permanentes["x_max_t"]]},
                (3, 2): {"type": "line", "valeurs":(sollicitations_permanentes["M32"], sollicitations_permanentes["Mmax_pd"],sollicitations_permanentes["M23"]), "positions": [sollicitations_permanentes["x_max_pd"]]},
                (4, 3): {"type": "line", "valeurs":(sollicitations_permanentes["M43"], sollicitations_permanentes["Mmax_r"],sollicitations_permanentes["M34"]), "positions": [sollicitations_permanentes["x_max_r"]]},
                (4, 1): {"type": "line", "valeurs":(sollicitations_permanentes["M41"], sollicitations_permanentes["Mmax_pg"],sollicitations_permanentes["M14"]), "positions": [sollicitations_permanentes["x_max_pg"]]}
            } 
            
            tranchants_permanents = {
                (1, 2): [(0, sollicitations_permanentes['V12']), (L/2, 0), (L, sollicitations_permanentes['V21'])],
                (3, 2): [(0, sollicitations_permanentes['V32']), (H, sollicitations_permanentes['V23'])],
                (4, 3): [(0, sollicitations_permanentes['V43']), (L/2, 0), (L, sollicitations_permanentes['V34'])],
                (4, 1): [(0, sollicitations_permanentes['V41']), (L/2, 0), (L, sollicitations_permanentes['V14'])]
            }
            
            reactions_permanents = {
                (1,2):(sollicitations_permanentes['R12'],sollicitations_permanentes['R21']),
                (4,3):(sollicitations_permanentes['R43'],sollicitations_permanentes['R34']),
            }
            
            normaux_permanents = {
                (3,2):[(0,sollicitations_permanentes['R34']+sollicitations_permanentes['R21']),(H,sollicitations_permanentes['R34']+sollicitations_permanentes['R21'])],
                (4,1):[(0, sollicitations_permanentes['R43'] + sollicitations_permanentes['R12']),(H,sollicitations_permanentes['R43'] + sollicitations_permanentes['R12'])],
            }
            
            charges_permanents = {
                "charges_lineiques_h":{
                    (0, True): (sollicitations_permanentes['p1'], "p1"),
                    (0, False): (sollicitations_permanentes['p2'], "p2"),
                },
                "charges_lineiques_v":{
                    (0,True): (sollicitations_permanentes['q1'],sollicitations_permanentes['q2'], "pt2", "pt1"),
                    (1,False): (sollicitations_permanentes['q1'],sollicitations_permanentes['q2'], "pt2", "pt1"),
                },
                "charges_ponctuelles_h":{}
            }
            
            sollicitations_UDL = calcul_sollicitations_sous_charges_UDL_1comp(et,er,ep,l,h,lr,donnees_sol_remblai["phi"],donnees_sol_remblai["hauteur"]) 
            moments_UDL = {
                (1, 2): {"type": "line", "valeurs":(sollicitations_UDL["M12"], sollicitations_UDL["Mmax_t"],sollicitations_UDL["M21"]), "positions": [sollicitations_UDL["x_max_t"]]},
                (3, 2): {"type": "line", "valeurs":(sollicitations_UDL["M32"], sollicitations_UDL["Mmax_pd"],sollicitations_UDL["M23"]), "positions": [sollicitations_UDL["x_max_pd"]]},
                (4, 3): {"type": "line", "valeurs":(sollicitations_UDL["M43"], sollicitations_UDL["Mmax_r"],sollicitations_UDL["M34"]), "positions": [sollicitations_UDL["x_max_r"]]},
                (4, 1): {"type": "line", "valeurs":(sollicitations_UDL["M41"], sollicitations_UDL["Mmax_pg"],sollicitations_UDL["M14"]), "positions": [sollicitations_UDL["x_max_pg"]]}
            } 
            
            tranchants_UDL = {
                (1, 2): [(0, sollicitations_UDL['V12']), (L/2, 0), (L, sollicitations_UDL['V21'])],
                (3,2): [(0, sollicitations_UDL['V32']), (H, sollicitations_UDL['V23'])],
                (4, 3): [(0, sollicitations_UDL['V43']), (L/2, 0), (L, sollicitations_UDL['V34'])],
                (4, 1): [(0, sollicitations_UDL['V41']), (H/2, 0), (H, sollicitations_UDL['V14'])]
            }
            
            reactions_UDL = {
                (1,2):(sollicitations_UDL['R12'],sollicitations_UDL['R21']),
                (4,3):(sollicitations_UDL['R43'],sollicitations_UDL['R34']),
            }
            
            normaux_UDL = {
                (3,2):[(0,sollicitations_UDL['R34']+sollicitations_UDL['R21']),(H,sollicitations_UDL['R34']+sollicitations_UDL['R21'])],
                (4,1):[(0, sollicitations_UDL['R43'] + sollicitations_UDL['R12']),(H,sollicitations_UDL['R43'] + sollicitations_UDL['R12'])],
            }
            
            charges_UDL = {
                "charges_lineiques_h":{
                    (0, True): (sollicitations_UDL['p1'], "UDL"),
                    (0, False): (sollicitations_UDL['p2'], "p2"),
                },
                "charges_lineiques_v":{
                    (0,True): (sollicitations_UDL['q1'],sollicitations_UDL['q2'], "q1", "q2"),
                    (1,False): (sollicitations_UDL['q1'],sollicitations_UDL['q2'], "q1", "q2"),
                },
                "charges_ponctuelles_h":{}
            }
            
            sollicitations_TS_ponc = calcul_sollicitations_max_sous_charges_TS_1comp(et,er,ep,l,h,lr,donnees_sol_remblai["phi"],donnees_sol_remblai["hauteur"])
            sollicitations_TS = calcul_sollicitations_sous_charges_TS_1comp(et,er,ep,l,h,lr,donnees_sol_remblai["phi"],donnees_sol_remblai["hauteur"]) 
            moments_TS = {
                (1, 2): {"type": "line", "valeurs":(sollicitations_TS["M12"], sollicitations_TS["Mmax_t"],sollicitations_TS["M21"]), "positions": [sollicitations_TS["x_max_t"]]},
                (3, 2): {"type": "line", "valeurs":(sollicitations_TS["M32"], sollicitations_TS["Mmax_pd"],sollicitations_TS["M23"]), "positions": [sollicitations_TS["x_max_pd"]]},
                (4, 3): {"type": "line", "valeurs":(sollicitations_TS["M43"], sollicitations_TS["Mmax_r"],sollicitations_TS["M34"]), "positions": [sollicitations_TS["x_max_r"]]},
                (4, 1): {"type": "line", "valeurs":(sollicitations_TS["M41"], sollicitations_TS["Mmax_pg"],sollicitations_TS["M14"]), "positions": [sollicitations_TS["x_max_pg"]]}
            } 
            
            tranchants_TS_tablier = []
            tranchants_ELU_tablier = []
            tranchants_ELS_tablier = []
            if sollicitations_TS_ponc['V12_i1'] and sollicitations_TS_ponc['V12_i2'] :
                tranchants_TS_tablier = [(0, sollicitations_TS_ponc['V12']), (sollicitations_TS_ponc['a'], sollicitations_TS_ponc['V12_i1']), (sollicitations_TS_ponc['a']+1.2, sollicitations_TS_ponc['V12_i2']), (L, sollicitations_TS_ponc['V21'])]
                tranchants_ELU_tablier = [(0, round(1.35*(sollicitations_permanentes["V12"] + sollicitations_UDL["V12"] + sollicitations_TS_ponc['V12']),2)), (sollicitations_TS_ponc['a'], round(1.35*(sollicitations_TS_ponc['V12_i1']),2)), (sollicitations_TS_ponc['a']+1.2, round(1.35*(sollicitations_TS_ponc['V12_i2']),2)), (L, round(1.35*(sollicitations_permanentes["V21"] + sollicitations_UDL["V21"] + sollicitations_TS_ponc['V21']),2))]
                tranchants_ELS_tablier = [(0, round(1.0*(sollicitations_permanentes["V12"] + sollicitations_UDL["V12"] + sollicitations_TS_ponc['V12']),2)), (sollicitations_TS_ponc['a'], round(1.0*(sollicitations_TS_ponc['V12_i1']),2)), (sollicitations_TS_ponc['a']+1.2, round(1.35*(sollicitations_TS_ponc['V12_i2']),2)), (L, round(1.0*(sollicitations_permanentes["V21"] + sollicitations_UDL["V21"] + sollicitations_TS_ponc['V21']),2))]
            elif sollicitations_TS_ponc['V12_i1']:
                tranchants_TS_tablier = [(0, sollicitations_TS_ponc['V12']), (sollicitations_TS_ponc['a'], sollicitations_TS_ponc['V12_i1']), (L, sollicitations_TS_ponc['V21'])]
                tranchants_ELU_tablier = [(0, round(1.35*(sollicitations_permanentes["V12"] + sollicitations_UDL["V12"] + sollicitations_TS_ponc['V12']),2)), (sollicitations_TS_ponc['a'], round(1.35*(sollicitations_TS_ponc['V12_i1']),2)), (L, round(1.35*(sollicitations_permanentes["V21"] + sollicitations_UDL["V21"] + sollicitations_TS_ponc['V21']),2))]
                tranchants_ELS_tablier = [(0, round(1.0*(sollicitations_permanentes["V12"] + sollicitations_UDL["V12"] + sollicitations_TS_ponc['V12']),2)), (sollicitations_TS_ponc['a'], round(1.0*(sollicitations_TS_ponc['V12_i1']),2)), (L, round(1.0*(sollicitations_permanentes["V21"] + sollicitations_UDL["V21"] + sollicitations_TS_ponc['V21']),2))]
            print(sollicitations_TS_ponc["Mmax_t"])
            print(sollicitations_TS["Mmax_t"])
            tranchants_TS = {
                (1, 2): tranchants_TS_tablier,
                (3,2): [(0, sollicitations_TS_ponc['V32']), (H, sollicitations_TS_ponc['V23'])],
                (4, 3): [(0, sollicitations_TS_ponc['V43']), (L/2, 0), (L, sollicitations_TS_ponc['V34'])],
                (4, 1): [(0, sollicitations_TS_ponc['V41']), (H/2, 0), (H, sollicitations_TS_ponc['V14'])]
            }
            
            reactions_TS = {
                (1,2):(sollicitations_TS['R12'],sollicitations_TS['R21']),
                (4,3):(sollicitations_TS['R43'],sollicitations_TS['R34']),
            }
            
            normaux_TS = {
                (3,2):[(0,sollicitations_TS['R34']+sollicitations_TS['R21']),(H,sollicitations_TS['R34']+sollicitations_TS['R21'])],
                (4,1):[(0, sollicitations_TS['R43'] + sollicitations_TS['R12']),(H,sollicitations_TS['R43'] + sollicitations_TS['R12'])],
            }
            charges_ponctuelles_h_TS = {}
            if L - sollicitations_TS_ponc['a'] < 1.2 :
                charges_ponctuelles_h_TS = {(0, True): [(sollicitations_TS_ponc['a'], sollicitations_TS_ponc['p1'], "TS")]}
            else:
                charges_ponctuelles_h_TS = {(0, True): [(sollicitations_TS_ponc['a'], sollicitations_TS_ponc['p1'], "TS"), (1.2 + sollicitations_TS_ponc['a'], sollicitations_TS_ponc['p1'], "TS")]}
            charges_TS = {
                "charges_lineiques_h":{
                    (0, False): (sollicitations_TS_ponc['p2'], "p2"),
                },
                "charges_lineiques_v":{
                    (0,True): (sollicitations_TS_ponc['q1'],sollicitations_TS_ponc['q2'], "q1", "q2"),
                    (1,False): (sollicitations_TS_ponc['q1'],sollicitations_TS_ponc['q2'], "q1", "q2"),
                },
                "charges_ponctuelles_h":charges_ponctuelles_h_TS
            }
            
            
            moments_ELU = {
                (1, 2): {"type": "poly", "valeurs":(round(1.35*(sollicitations_permanentes["M12"] + (sollicitations_TS["M12"] + sollicitations_UDL["M12"])),2), round(1.35*(sollicitations_permanentes["Mmax_t"] + sollicitations_UDL["Mmax_t"] + sollicitations_TS["Mmax_t"]),2),round(1.35*(sollicitations_permanentes["M21"] + sollicitations_UDL["M21"] + sollicitations_TS["M21"]),2))},
                (3, 2): {"type": "poly", "valeurs":(round(1.35*(sollicitations_permanentes["M32"] + sollicitations_UDL["M32"] + sollicitations_TS["M32"]),2), round(1.35*(sollicitations_permanentes["Mm_pd"] + sollicitations_UDL["Mm_pd"] + sollicitations_TS["Mm_pd"])),round(1.35*(sollicitations_permanentes["M23"] + sollicitations_UDL["M23"] + sollicitations_TS["M23"]),2))},
                (4, 3): {"type": "poly", "valeurs":(round(1.35*(sollicitations_permanentes["M43"] + sollicitations_UDL["M43"] + sollicitations_TS["M43"]),2), round(1.35*(sollicitations_permanentes["Mmax_r"] + sollicitations_UDL["Mmax_r"] + sollicitations_TS["Mmax_r"])),round(1.35*(sollicitations_permanentes["M34"] + sollicitations_UDL["M34"] + sollicitations_TS["M34"]),2))},
                (4, 1): {"type": "poly", "valeurs":(round(1.35*(sollicitations_permanentes["M41"] + sollicitations_UDL["M41"] + sollicitations_TS["M41"]),2), round(1.35*(sollicitations_permanentes["Mm_pg"] + sollicitations_UDL["Mm_pg"] + sollicitations_TS["Mm_pg"])),round(1.35*(sollicitations_permanentes["M14"] + sollicitations_UDL["M14"] + sollicitations_TS["M14"]),2))}
            } 
            
            tranchants_ELU = {
                (1, 2): tranchants_ELU_tablier,
                (3,2): [(0, round(1.35*(sollicitations_permanentes['V32'] + sollicitations_UDL['V32'] + sollicitations_TS_ponc['V32']),2)), (H, round(1.35*(sollicitations_permanentes['V23'] + sollicitations_UDL['V23'] + sollicitations_TS_ponc['V23']),2))],
                (4, 3): [(0, round(1.35*(sollicitations_permanentes['V43'] + sollicitations_UDL['V43'] + sollicitations_TS_ponc['V43']),2)), (L/2, 0), (L, round(1.35*(sollicitations_permanentes['V34'] + sollicitations_UDL['V34'] + sollicitations_TS_ponc['V34']),2))],
                (4, 1): [(0, round(1.35*(sollicitations_permanentes['V41'] + sollicitations_UDL['V41'] + sollicitations_TS_ponc['V41']),2)), (H/2, 0), (H, round(1.35*(sollicitations_permanentes['V14'] + sollicitations_UDL['V14'] + sollicitations_TS_ponc['V14']),2))]
            }
            
            reactions_ELU = {
                (1,2):(round(1.35*(sollicitations_permanentes['R12'] + sollicitations_UDL['R12'] + sollicitations_TS_ponc['R12']),2),round(1.35*(sollicitations_permanentes['R21'] + sollicitations_UDL['R21'] + sollicitations_TS_ponc['R21']),2)),
                (4,3):(round(1.35*(sollicitations_permanentes['R43'] + sollicitations_UDL['R43'] + sollicitations_TS_ponc['R43']),2),round(1.35*(sollicitations_permanentes['R34'] + sollicitations_UDL['R34'] + sollicitations_TS_ponc['R34']),2)),
            }
            
            normaux_ELU = {
                (3,2):[(0, round(1.35*(sollicitations_permanentes['R34']  + sollicitations_UDL['R34'] + sollicitations_TS_ponc['R34']+ sollicitations_permanentes['R21'] + sollicitations_UDL['R21'] + sollicitations_TS_ponc['R21']),2)),(H, round(1.35*(sollicitations_permanentes['R34'] + sollicitations_UDL['R34'] + sollicitations_TS_ponc['R34']+ sollicitations_permanentes['R21']  + sollicitations_UDL['R21'] + sollicitations_TS_ponc['R21']),2))],
                (4,1):[(0, round(1.35*(sollicitations_permanentes['R43'] + sollicitations_UDL['R43'] + sollicitations_TS_ponc['R43'] + sollicitations_permanentes['R12'] + sollicitations_UDL['R12'] + sollicitations_TS_ponc['R12']),2)),(H, round(1.35*(sollicitations_permanentes['R43']  + sollicitations_UDL['R43'] + sollicitations_TS_ponc['R43'] +  sollicitations_permanentes['R12'] + sollicitations_UDL['R12'] + sollicitations_TS_ponc['R12']),2))],
            }  
            
            moments_ELS = {
                (1, 2): {"type": "line", "valeurs":(round(1.0*(sollicitations_permanentes["M12"] + (sollicitations_TS["M12"] + sollicitations_UDL["M12"])),2), round(1.0*(sollicitations_permanentes["Mmax_t"] + sollicitations_UDL["Mmax_t"] + sollicitations_TS["Mmax_t"]),2),round(1.0*(sollicitations_permanentes["M21"] + sollicitations_UDL["M21"] + sollicitations_TS["M21"]),2))},
                (3, 2): {"type": "line", "valeurs":(round(1.0*(sollicitations_permanentes["M32"] + sollicitations_UDL["M32"] + sollicitations_TS["M32"]),2), round(1.0*(sollicitations_permanentes["Mm_pd"] + sollicitations_UDL["Mm_pd"] + sollicitations_TS["Mm_pd"])),round(1.0*(sollicitations_permanentes["M23"] + sollicitations_UDL["M23"] + sollicitations_TS["M23"]),2))},
                (4, 3): {"type": "poly", "valeurs":(round(1.0*(sollicitations_permanentes["M43"] + sollicitations_UDL["M43"] + sollicitations_TS["M43"]),2), round(1.0*(sollicitations_permanentes["Mmax_r"] + sollicitations_UDL["Mmax_r"] + sollicitations_TS["Mmax_r"])),round(1.0*(sollicitations_permanentes["M34"] + sollicitations_UDL["M34"] + sollicitations_TS["M34"]),2))},
                (4, 1): {"type": "poly", "valeurs":(round(1.0*(sollicitations_permanentes["M41"] + sollicitations_UDL["M41"] + sollicitations_TS["M41"]),2), round(1.0*(sollicitations_permanentes["Mm_pg"] + sollicitations_UDL["Mm_pg"] + sollicitations_TS["Mm_pg"])),round(1.0*(sollicitations_permanentes["M14"] + sollicitations_UDL["M14"] + sollicitations_TS["M14"]),2))}
            } 
            
            tranchants_ELS = {
                (1, 2): tranchants_ELS_tablier,
                (3,2): [(0, round(1.0*(sollicitations_permanentes['V32'] + sollicitations_UDL['V32'] + sollicitations_TS_ponc['V32']),2)), (H, round(1.0*(sollicitations_permanentes['V23'] + sollicitations_UDL['V23'] + sollicitations_TS_ponc['V23']),2))],
                (4, 3): [(0, round(1.0*(sollicitations_permanentes['V43'] + sollicitations_UDL['V43'] + sollicitations_TS_ponc['V43']),2)), (L/2, 0), (L, round(1.0*(sollicitations_permanentes['V34'] + sollicitations_UDL['V34'] + sollicitations_TS_ponc['V34']),2))],
                (4, 1): [(0, round(1.0*(sollicitations_permanentes['V41'] + sollicitations_UDL['V41'] + sollicitations_TS_ponc['V41']),2)), (H/2, 0), (H, round(1.0*(sollicitations_permanentes['V14'] + sollicitations_UDL['V14'] + sollicitations_TS_ponc['V14']),2))]
            }
            
            reactions_ELS = {
                (1,2):(round(1.0*(sollicitations_permanentes['R12'] + sollicitations_UDL['R12'] + sollicitations_TS_ponc['R12']),2),round(1.0*(sollicitations_permanentes['R21'] + sollicitations_UDL['R21'] + sollicitations_TS_ponc['R21']),2)),
                (4,3):(round(1.0*(sollicitations_permanentes['R43'] + sollicitations_UDL['R43'] + sollicitations_TS_ponc['R43']),2),round(1.0*(sollicitations_permanentes['R34'] + sollicitations_UDL['R34'] + sollicitations_TS_ponc['R34']),2)),
            }
            
            normaux_ELS = {
                (3,2):[(0, sollicitations_permanentes['R34']  + sollicitations_UDL['R34'] + sollicitations_TS_ponc['R34']+ sollicitations_permanentes['R21'] + sollicitations_UDL['R21'] + sollicitations_TS_ponc['R21']),(H, sollicitations_permanentes['R34'] + sollicitations_UDL['R34'] + sollicitations_TS_ponc['R34']+ sollicitations_permanentes['R21']  + sollicitations_UDL['R21'] + sollicitations_TS_ponc['R21'])],
                (4,1):[(0, sollicitations_permanentes['R43'] + sollicitations_UDL['R43'] + sollicitations_TS_ponc['R43'] + sollicitations_permanentes['R12'] + sollicitations_UDL['R12'] + sollicitations_TS_ponc['R12']),(H, sollicitations_permanentes['R43']  + sollicitations_UDL['R43'] + sollicitations_TS_ponc['R43'] +  sollicitations_permanentes['R12'] + sollicitations_UDL['R12'] + sollicitations_TS_ponc['R12'])],
            }
            
            return {
                "Comb. ELU":{
                    "moments": moments_ELU,
                    "efforts_tranchants": tranchants_ELU,
                    "effort_normaux": normaux_ELU,
                    "reactions": reactions_ELU
                },
                "Comb. ELS":{
                    "moments": moments_ELS,
                    "efforts_tranchants": tranchants_ELS,
                    "effort_normaux": normaux_ELS,
                    "reactions": reactions_ELS
                },
                "Charges TS":{
                    "charges": charges_TS,
                    "moments": moments_TS,
                    "efforts_tranchants": tranchants_TS,
                    "effort_normaux": normaux_TS,
                    "reactions": reactions_TS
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
                }
            }
