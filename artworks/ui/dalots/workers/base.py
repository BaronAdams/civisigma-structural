from PySide6.QtCore import QRunnable, Slot, Signal, QObject
import traceback
import time

class WorkerSignals(QObject):
    finished = Signal(dict)
    error = Signal(str)

class BaseCalculationWorker(QRunnable):
    def __init__(self, state, hash_courant):
        super().__init__()
        self.state = state
        self.hash_courant = hash_courant
        self.signals = WorkerSignals()

    @Slot()
    def run(self):
        raise NotImplementedError("Le Worker doit implémenter run().")
    
class BilansWorker(BaseCalculationWorker):
    @Slot()
    def run(self):
        try:
            time.sleep(2)  # Simule un calcul
            geo = self.state.data.get("Géométrie", {})
            debit = self.state.data.get("Hydraulique", {}).get("debit", 10)

            surface = geo.get("largeur", 1) * geo.get("hauteur", 1)
            vitesse = debit / surface

            resultats = {
                "surface": surface,
                "vitesse": round(vitesse, 2)
            }
            self.signals.finished.emit(resultats)
        except Exception:
            self.signals.error.emit(traceback.format_exc())

class FerraillageWorker(BaseCalculationWorker):
    @Slot()
    def run(self):
        try:
            time.sleep(4)  # Simule un calcul plus long
            largeur = self.state.data.get("Géométrie", {}).get("largeur", 1)
            ferraille = largeur * 120  # Formule simplifiée fictive
            resultats = {
                "longueur_acier": ferraille,
                "type": "HA12"
            }
            self.signals.finished.emit(resultats)
        except Exception:
            self.signals.error.emit(traceback.format_exc())