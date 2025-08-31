from PySide6.QtCore import Slot
import traceback
import time
import sys
from pathlib import Path
# current_dir = Path(__file__).parent
# sys.path.append(str(current_dir.parent))
from artworks.ui.dalots.workers.base import BaseCalculationWorker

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

