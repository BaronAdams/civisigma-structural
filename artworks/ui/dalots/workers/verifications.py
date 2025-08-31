from PySide6.QtCore import Slot
import traceback
import time
import sys
from pathlib import Path
# current_dir = Path(__file__).parent
# sys.path.append(str(current_dir.parent))
from artworks.ui.dalots.workers.base import BaseCalculationWorker

class VerificationWorker(BaseCalculationWorker):
    @Slot()
    def run(self):
        try:
            time.sleep(3)  # Simule un calcul long
            geom = self.state.data.get("Géométrie", {})
            mat = self.state.data.get("Matériau", {})

            largeur = geom.get("largeur", 1)
            hauteur = geom.get("hauteur", 1)
            resistance = mat.get("résistance", 25)

            effort = largeur * hauteur * resistance
            conforme = effort > 400

            resultats = {
                "effort": effort,
                "conforme": conforme
            }
            self.signals.finished.emit(resultats)
        except Exception:
            self.signals.error.emit(traceback.format_exc())
