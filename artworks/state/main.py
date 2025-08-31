# state.py
import os
import json
import zipfile
import hashlib
from datetime import datetime
from PySide6.QtWidgets import QMessageBox

class ProjetState:
    def __init__(self, nom, description, chemin, type_ouvrage="Dalot", data=None):
        self.nom = nom
        self.description = description
        self.chemin = chemin
        self.type_ouvrage = type_ouvrage
        if data:
            self.data = data
        elif type_ouvrage == "Dalot":
            self.data = {
                "Matériau": {},
                "Géométrie": {},
                "Hydraulique": {},
                "Voie portée": {},
                "Chaussée": {},
                "Murs en aile": {},
                "Vérifications": {},
                "Terrains": {},
                "Talus": {},
                "Bilans": {
                    "Charges permanentes":{},    
                    "Charges UDL":{},    
                    "Charges TS":{},    
                    "Comb. ELU":{},    
                    "Comb. ELS":{},    
                },
                "Ferraillage":{
                    "Tablier":{},
                    "Radier":{},
                    "Piedroit":{}    
                },
                "NeedRecalculation":{
                    "Ferraillage":False,
                    "Bilans":False,
                    "Vérifications":False
                },
                "WaitForRemakeCanvas":None,
                "last_save_date":None
            }
        elif type_ouvrage == "Mur de soutenement":
            self.data = {
                "Normes": {},
                "Matériaux": {},
                "Géométrie": {},
                "Terrains": {},
                "Paramètres sismiques": {},
                "Paramètres tassement": {},
                "Bilans": {},
                "Vérifications": {
                    "Internes":{},
                    "Externes":{}
                },
                "Ferraillage": {
                    "Voile":{},
                    "Semelle":{},
                    "Contrefort":{}
                },
                "hashes":{},
                "last_save_date":None
            }
        elif type_ouvrage == "Dalle pleine":
            self.data = {
                "Matériaux": {},
                "Géométrie": {},
                "Chargement": {},
                "Bilans": {},
                "Vérifications": {},
                "Ferraillage": {
                    # "Voile":{},
                    # "Semelle":{},
                    # "Contrefort":{}
                },
                "hashes":{},
                "last_save_date":None
            }

    # def update(self, section, donnees, subsection=None):
    #     if not subsection:
    #         self.data[section] = donnees
    #     else:
    #         if section == "Ferraillage" or section == "Bilans":
    #             if self.type_ouvrage in ["Dalot","Mur de soutenement"]:
    #                 for k in donnees.keys():
    #                     self.data[section][subsection][k] = donnees[k]
    #             else:
    #                 self.data[section][subsection] = donnees
    #         else:
    #             self.data[section][subsection] = donnees
    
    def save(self,parent_widget=None):
        self.data["last_save_date"] = datetime.now().isoformat()
        temp_json = json.dumps({
                "nom": self.nom,
                "description": self.description,
                "type": self.type_ouvrage,
                "data": self.data
            })
        try:
            with zipfile.ZipFile(self.chemin, "w") as zf:
                zf.writestr("data.json", temp_json)
            return True
        except Exception as e:
            QMessageBox.critical(parent_widget, "Erreur", f"Erreur lors de la sauvegarde : {e}")
            return False
    
    # def save(self, parent_widget=None):
    #     """
    #     Sauvegarde l'état du projet dans un fichier .cvstr (format zip).
    #     Si un fichier du même nom existe, demande confirmation à l'utilisateur.
    #     """
    #     if os.path.exists(self.chemin):
    #         reponse = QMessageBox.question(
    #             parent_widget,
    #             "Fichier existant",
    #             f"Un fichier '{os.path.basename(self.chemin)}' existe déjà. Voulez-vous l'écraser ?",
    #             QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No
    #         )
    #         if reponse != QMessageBox.StandardButton.Yes:
    #             return  # Ne pas sauvegarder

    #     try:
    #         self.data["last_save_date"] = datetime.now().isoformat()

    #         contenu = {
    #             "nom": self.nom,
    #             "description": self.description,
    #             "type": self.type_ouvrage,
    #             "data": self.data
    #         }
    #         temp_json = json.dumps(contenu, indent=2)

    #         with zipfile.ZipFile(self.chemin, "w") as zf:
    #             zf.writestr("data.json", temp_json)

    #     except Exception as e:
    #         if parent_widget:
    #             QMessageBox.critical(parent_widget, "Erreur de sauvegarde", str(e))
    #         else:
    #             raise
     
    def compute_hash(self, obj) -> str:
        try:
            serialized = json.dumps(obj, sort_keys=True)
            return hashlib.sha256(serialized.encode()).hexdigest()
        except Exception:
            return ""
    
    def update(self, section: str, donnees: dict, subsection=None):
        """Met à jour une section + ses hashes par sous-clé"""
        
        if not subsection:
            self.data[section] = donnees
        else:
            if section in ["Ferraillage","Vérifications"]:
                for k in donnees.keys():
                    self.data[section][subsection][k] = donnees[k]
            else:
                self.data[section][subsection] = donnees


    def get_inputs_hash(self, sections: list[str], keys_per_section: dict = None) -> str:
        """
        Retourne un hash global qui concatène les hashes demandés par section et clés.
        keys_per_section = {section: [list_des_clés]} ou None pour tout section.
        """
        hashes_to_hash = {}

        for section in sorted(sections):
            section_hashes = self.data.get("hashes", {}).get(section, {})
            if not section_hashes:
                # Si pas de hash connu, on met un hash vide
                hashes_to_hash[section] = "__missing__"
                continue

            # Si aucune clé précise, on prend hash global de la section
            if not keys_per_section or section not in keys_per_section:
                hashes_to_hash[section] = section_hashes.get("__section__", "__missing__")
            else:
                # Sinon on concatène les hashes des sous-keys demandées
                concat_subhash = ""
                for k in sorted(keys_per_section[section]):
                    concat_subhash += section_hashes.get(k, "__missing__")
                # On hash cette concaténation
                hashes_to_hash[section] = self.compute_hash(concat_subhash)

        return self.compute_hash(hashes_to_hash)
        
    @staticmethod
    def load(filepath):
        """
        Charge un fichier .cvstr et retourne une instance de ProjetState
        """
        if not zipfile.is_zipfile(filepath):
            raise ValueError("Fichier invalide")

        with zipfile.ZipFile(filepath, 'r') as zf:
            if "data.json" not in zf.namelist():
                raise ValueError("Fichier de projet corrompu ou incomplet")

            contenu = json.loads(zf.read("data.json"))

        return ProjetState(
            nom=contenu.get("nom"),
            description=contenu.get("description"),
            chemin=filepath,
            type_ouvrage=contenu.get("type"),
            data=contenu.get("data")
        )
        
dalot_default_state = ProjetState("Dalot Test","Description dalot test","Documents/dalot-test.cvstr")
dalle_pleine_default_state = ProjetState("Dalle pleine Test","Description dalle pleine test","Documents/dalle_pleine-test.cvstr","Dalle pleine")
mur_soutenement_default_state = ProjetState("Mur de soutènement Test","Description mur de soutènement test","Documents/mur-soutenement-test.cvstr","Mur de soutenement")