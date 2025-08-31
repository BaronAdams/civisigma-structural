from PySide6.QtCore import Signal, QRunnable, QObject
import traceback
import sys
from pathlib import Path
# current_dir = Path(__file__).parent
# sys.path.append(str(current_dir.parent))
from artworks.modules.ouvrages.dalots.ferraillage import calcul_ferraillage_dalot

class WorkerSignals(QObject):
    finished = Signal(dict)
    error = Signal(str)

class FerraillageWorker(QRunnable):
    def __init__(self, state, hash_courant):
        super().__init__()
        self.state = state
        self.hash_courant = hash_courant
        self.signals = WorkerSignals()
        
    def run(self):
        try:
            print("Debut du calcul de ferraillage")
            nb_ouvertures = self.state.data["Géométrie"].get("nombre_ouvertures")
            et, er, ep = self.state.data["Géométrie"].get("epaisseur_tablier"),self.state.data["Géométrie"].get("epaisseur_radier"),self.state.data["Géométrie"].get("epaisseur_piedroit")
            l, h = self.state.data["Géométrie"].get("largeur_ouverture") , self.state.data["Géométrie"].get("hauteur_ouverture") 
            bilans = self.state.data.get("Bilans")
            bilans_elu = bilans["Comb. ELU"]
            bilans_els = bilans["Comb. ELS"]
            if nb_ouvertures == 1:
                MEd_t_tr = abs(bilans_elu["moments"][(1,2)]["valeurs"][1])
                Mser_t_tr= abs(bilans_els["moments"][(1,2)]["valeurs"][1])
                MEd_t_a= max( abs(bilans_elu["moments"][(1,2)]["valeurs"][0]), abs(bilans_elu["moments"][(1,2)]["valeurs"][2]) )
                Mser_t_a= max( abs(bilans_els["moments"][(1,2)]["valeurs"][0]), abs(bilans_els["moments"][(1,2)]["valeurs"][2]) )
                MEd_r_tr= abs(bilans_elu["moments"][(4,3)]["valeurs"][1])
                Mser_r_tr= abs(bilans_els["moments"][(4,3)]["valeurs"][1])
                MEd_r_a= max( abs(bilans_elu["moments"][(4,3)]["valeurs"][0]), abs(bilans_elu["moments"][(4,3)]["valeurs"][2]) )
                Mser_r_a= max( abs(bilans_els["moments"][(4,3)]["valeurs"][0]), abs(bilans_els["moments"][(4,3)]["valeurs"][2]) )
                MEd_p_a = max( abs(bilans_elu["moments"][(4,1)]["valeurs"][0]), abs(bilans_elu["moments"][(4,1)]["valeurs"][-1]), abs(bilans_elu["moments"][(3,2)]["valeurs"][0]), abs(bilans_elu["moments"][(3,2)]["valeurs"][-1]) )
                Mser_p_a = max( abs(bilans_els["moments"][(4,1)]["valeurs"][0]), abs(bilans_els["moments"][(4,1)]["valeurs"][-1]), abs(bilans_els["moments"][(3,2)]["valeurs"][0]), abs(bilans_els["moments"][(3,2)]["valeurs"][-1]) )
                MEd_p_tr = max(abs(bilans_elu["moments"][(4,1)]["valeurs"][1]), abs(bilans_elu["moments"][(3,2)]["valeurs"][1]))
                Mser_p_tr= max(abs(bilans_els["moments"][(4,1)]["valeurs"][1]), abs(bilans_els["moments"][(3,2)]["valeurs"][1]))
                NEd_p = max((y for x in bilans_elu["effort_normaux"].values() for y in x), key=lambda x : abs(x[1]))[1]
                Nser_p = max((y for x in bilans_els["effort_normaux"].values() for y in x), key=lambda x : abs(x[1]))[1]
            elif nb_ouvertures == 2 :
                MEd_t_tr = max(abs(bilans_elu["moments"][(1,2)]["valeurs"][1]),abs(bilans_elu["moments"][(2,3)]["valeurs"][1]))
                Mser_t_tr= max(abs(bilans_els["moments"][(1,2)]["valeurs"][1]),abs(bilans_els["moments"][(2,3)]["valeurs"][1]))
                MEd_t_a= max( abs(bilans_elu["moments"][(1,2)]["valeurs"][0]), abs(bilans_elu["moments"][(1,2)]["valeurs"][-1]), abs(bilans_elu["moments"][(2,3)]["valeurs"][0]), abs(bilans_elu["moments"][(2,3)]["valeurs"][-1]) )
                Mser_t_a= max( abs(bilans_els["moments"][(1,2)]["valeurs"][0]), abs(bilans_els["moments"][(1,2)]["valeurs"][-1]), abs(bilans_els["moments"][(2,3)]["valeurs"][0]), abs(bilans_els["moments"][(2,3)]["valeurs"][-1]) )
                MEd_r_tr= max(abs(bilans_elu["moments"][(6,5)]["valeurs"][1]),abs(bilans_elu["moments"][(5,4)]["valeurs"][1]))
                Mser_r_tr= max(abs(bilans_els["moments"][(6,5)]["valeurs"][1]),abs(bilans_els["moments"][(5,4)]["valeurs"][1]))
                MEd_r_a= max( abs(bilans_elu["moments"][(6,5)]["valeurs"][0]), abs(bilans_elu["moments"][(6,5)]["valeurs"][-1]), abs(bilans_elu["moments"][(5,4)]["valeurs"][0]), abs(bilans_elu["moments"][(5,4)]["valeurs"][-1]) )
                Mser_r_a= max( abs(bilans_els["moments"][(6,5)]["valeurs"][0]), abs(bilans_els["moments"][(6,5)]["valeurs"][-1]), abs(bilans_els["moments"][(5,4)]["valeurs"][0]), abs(bilans_els["moments"][(5,4)]["valeurs"][-1]) )
                MEd_p_a = max( abs(bilans_elu["moments"][(6,1)]["valeurs"][0]), abs(bilans_elu["moments"][(6,1)]["valeurs"][-1]), abs(bilans_elu["moments"][(5,2)]["valeurs"][0]), abs(bilans_elu["moments"][(5,2)]["valeurs"][-1]), abs(bilans_elu["moments"][(4,3)]["valeurs"][0]), abs(bilans_elu["moments"][(4,3)]["valeurs"][-1]))
                Mser_p_a = max( abs(bilans_els["moments"][(6,1)]["valeurs"][0]), abs(bilans_els["moments"][(6,1)]["valeurs"][-1]), abs(bilans_els["moments"][(5,2)]["valeurs"][0]), abs(bilans_els["moments"][(5,2)]["valeurs"][-1]), abs(bilans_els["moments"][(4,3)]["valeurs"][0]), abs(bilans_els["moments"][(4,3)]["valeurs"][-1]))
                MEd_p_tr = max(abs(bilans_elu["moments"][(6,1)]["valeurs"][1]), abs(bilans_elu["moments"][(5,2)]["valeurs"][1]), abs(bilans_elu["moments"][(4,3)]["valeurs"][1]))
                Mser_p_tr= max(abs(bilans_els["moments"][(6,1)]["valeurs"][1]), abs(bilans_els["moments"][(5,2)]["valeurs"][1]), abs(bilans_els["moments"][(4,3)]["valeurs"][1]))
                NEd_p = max((y for x in bilans_elu["effort_normaux"].values() for y in x), key=lambda x : abs(x[1]))[1]
                Nser_p = max((y for x in bilans_els["effort_normaux"].values() for y in x), key=lambda x : abs(x[1]))[1]
            print("MEd_t_tr = ",MEd_t_tr)
            print("MEd_r_tr = ",MEd_r_tr)
            ferraillage = calcul_ferraillage_dalot(
                Mser_t_a=Mser_t_a,
                MEd_t_tr=MEd_t_tr,
                Mser_t_tr=Mser_t_tr,
                MEd_r_a=MEd_r_a,
                Mser_r_a=Mser_r_a,
                MEd_r_tr=MEd_r_tr,
                Mser_r_tr=Mser_r_tr,
                MEd_p_a=MEd_p_a,
                Mser_p_a=Mser_p_a,
                MEd_p_tr=MEd_p_tr,
                Mser_p_tr=Mser_p_tr,
                NEd_p=NEd_p,
                Nser_p=Nser_p,
                MEd_t_a= MEd_t_a,
                et=et,
                er=er,
                ep=ep,
                h=h,
                classe_exposition=self.state.data["Matériau"].get("classe_exposition"),
                cnom=self.state.data["Matériau"].get("c_nom"),
                diametre_barre=self.state.data["Matériau"].get("diametre_barre"),
                classe_beton=self.state.data["Matériau"].get("classe_beton"),
                classe_acier=self.state.data["Matériau"].get("classe_acier"),
                classe_ciment=self.state.data["Matériau"].get("classe_ciment")
            )
            print(ferraillage)
            # self.state.update("Ferraillage",ferraillage)
            self.signals.finished.emit(ferraillage)
        except Exception as e:
            self.signals.error.emit(str(e))
            # self.signals.error.emit(traceback.format_exc())