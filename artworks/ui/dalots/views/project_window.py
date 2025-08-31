from PySide6.QtWidgets import QApplication, QMainWindow, QWidget,QLabel, QProgressDialog,QProgressBar, QMessageBox, QToolButton, QFileDialog, QVBoxLayout, QHBoxLayout, QPushButton, QSizePolicy
from PySide6.QtGui import QIcon
from PySide6.QtCore import Qt, QSize, QThreadPool

import sys
import numpy as np
from pathlib import Path
from matplotlib.backends.backend_qt5agg import FigureCanvasQTAgg as FigureCanvas
from matplotlib.figure import Figure
from matplotlib.patches import Polygon
# current_dir = Path(__file__).parent
# sys.path.append(str(current_dir.parent))
from artworks.ui.dalots.views.geometrie import GeometrieDialog
from artworks.ui.dalots.views.hydraulique import HydrauliqueDialog
from artworks.ui.dalots.views.materiaux import MateriauxDialog
from artworks.ui.dalots.views.murs_en_aile import MursEnAileDialog
from artworks.ui.dalots.views.talus import TalusDialog
from artworks.ui.dalots.views.terrains import TerrainsDialog
from artworks.ui.dalots.views.voie_portee import VoiePorteeDialog
from artworks.ui.dalots.views.chaussee import ChausseeDialog
from artworks.ui.dalots.views.ferraillage_radier_1_comp import FerraillageRadier1Comp
from artworks.ui.dalots.views.ferraillage_tablier_1_comp import FerraillageTablier1Comp
from artworks.ui.dalots.views.ferraillage_radier_2_3_comp import FerraillageRadier2_3Comp
from artworks.ui.dalots.views.ferraillage_tablier_2_3_comp import FerraillageTablier2_3Comp
from artworks.ui.dalots.views.ferraillage_piedroit import FerraillagePiedroit
from artworks.ui.dalots.workers.bilans import BilansWorker
from artworks.ui.dalots.workers.ferraillage import FerraillageWorker
from artworks.ui.dalots.workers.verifications import VerificationWorker
from artworks.ui.dalots.workers.canvas import CanvasUpdateWorker
from artworks.ui.dalots.generated.project_window import Ui_MainWindow
# sys.path.append(str(current_dir.parent.parent.parent))
from artworks.modules.ouvrages.dalots.ferraillage import calcul_ferraillage_dalot
from artworks.modules.ouvrages.dalots.comp1.bilans import bilans_1comp
from artworks.modules.ouvrages.dalots.comp2.bilans import bilans_2comp
from artworks.modules.ouvrages.dalots.comp3.bilans import bilans_3comp
from artworks.state.main import ProjetState, dalot_default_state
from artworks.state.result_dependencies import RESULT_DEPENDENCIES

class OutputDialogManager:
    def __init__(self, parent_window, threadpool):
        self.parent = parent_window
        self.threadpool = threadpool
        self.current_worker = None
        
    def open_result_dialog(self, section):
        self.parent.reset_left_action_check(section)
        self.subsection = None
        if section in ["Tablier","Radier","Piedroit"]:
            self.subsection = section
            section = "Ferraillage"
            print("Nouvelle section :",section)
        # keys_per_section est le dict {section: [paramètres nécessaires]} dans RESULT_DEPENDENCIES
        input_sections = list(RESULT_DEPENDENCIES.get(section, {}).keys())
        keys_per_section = RESULT_DEPENDENCIES.get(section, {})
        if self.subsection :
            pass
        else:
            self.dialog = DialogFactory.create_dialog(name=section,manager=self.parent.dialog_manager, state=self.parent.state, is_new_project=self.parent.is_new_project)
        
        current_hash = self.parent.state.get_inputs_hash(input_sections, keys_per_section)
        print("Hash courant :",current_hash)
        last_hash = self.parent.state.data["hashes"].get(section, {})
        print("Dernier hash :",last_hash)

        # Si hash inchangé et données déjà calculées → on ouvre direct
        if last_hash == current_hash and self.parent.state.data.get(section):
            print("Les deux hash sont identiques")
            if self.subsection:
                self.dialog = DialogFactory.create_dialog(name=self.subsection,manager=self.parent.dialog_manager, state=self.parent.state, is_new_project=self.parent.is_new_project)
            self.dialog.exec()
            return
        print("Les deux hash ne sont pas identiques")

        pron = "du" if section in ["Ferraillage","Bilans"] else "des"
        # Affichage d'une ProgressBar
        if self.parent.is_new_project:
            self.loading = QProgressDialog(f"Calcul de {section}...", None, 0, 0, self.parent)
        else:
            self.loading = QProgressDialog(f"Données mises à jour. Recalcul {pron} {section}...", None, 0, 0, self.parent)
        self.loading.setWindowTitle("Calcul en cours")
        self.loading.setModal(True)
        self.loading.setCancelButton(None)
        self.loading.show()

        self.current_worker = WorkerFactory.create_worker(name=section, state=self.parent.state, hash=current_hash)
        self.current_worker.signals.finished.connect(lambda res: self.on_result_ready(section, res, current_hash))
        self.current_worker.signals.error.connect(lambda err: self.on_error(err))
        self.threadpool.start(self.current_worker)

    def on_result_ready(self, section, result, current_hash):
        self.loading.close()
        self.parent.state.update(section, result)
        self.parent.state.data.setdefault("hashes", {})[section] = current_hash
        if self.subsection:
            self.dialog = DialogFactory.create_dialog(name=self.subsection,manager=self.parent.dialog_manager, state=self.parent.state, is_new_project=self.parent.is_new_project)
        self.dialog.exec()
    
    def on_error(self, error_msg):
        self.loading.close()
        QMessageBox.critical(self.parent(), "Erreur de calcul", error_msg)

class InputDialogManager:
    def __init__(self, parent):
        self.parent = parent
        self.steps = ["Matériau","Voie portée","Chaussée","Terrains","Talus", "Géométrie","Murs en aile","Hydraulique"]
        self.current_index = 0
        self.parent.showMaximized()

    def start(self):
        self.open_dialog(self.steps[0])

    def open_dialog(self, step_name):
        self.current_index = self.steps.index(step_name)
        self.parent.reset_right_action_check(step_name)
        dialog = DialogFactory.create_dialog(name = step_name, state = self.parent.state, manager = self, is_new_project = self.parent.is_new_project)
        dialog.exec()

    def next(self):
        self.current_index += 1
        if self.current_index < len(self.steps):
            self.open_dialog(self.steps[self.current_index])

    def previous(self):
        self.current_index -= 1
        if self.current_index >= 0:
            self.open_dialog(self.steps[self.current_index])

class DialogFactory:
    @staticmethod
    def create_dialog(name=None, manager=None,state={"Matériau": {},
                "Géométrie": {},
                "Hydraulique": {},
                "Voie portée": {},
                "Chaussée": {},
                "Murs en aile": {},
                "Vérifications": {},
                "Terrains": {},
                "Talus": {}}, is_new_project = True):
        nb_ouvertures = state.data["Géométrie"].get("nombre_ouvertures")
        if name == "Géométrie":
            return GeometrieDialog(manager=manager, state=state, is_new_project = is_new_project)
        elif name == "Matériau":
            return MateriauxDialog(manager=manager, state=state, is_new_project = is_new_project)
        elif name == "Voie portée":
            return VoiePorteeDialog(manager=manager, state=state, is_new_project = is_new_project)
        elif name == "Chaussée":
            return ChausseeDialog(manager=manager, state=state, is_new_project = is_new_project)
        elif name == "Terrains":
            return TerrainsDialog(manager=manager, state=state, is_new_project = is_new_project)
        elif name == "Talus":
            return TalusDialog(manager=manager, state=state, is_new_project = is_new_project)
        elif name == "Murs en aile":
            return MursEnAileDialog(manager=manager, state=state, is_new_project = is_new_project)
        elif name == "Hydraulique":
            return HydrauliqueDialog(manager=manager, state=state, is_new_project = is_new_project)
        elif name == "Tablier":
            if nb_ouvertures == 1:
                return FerraillageTablier1Comp(state=state)
            else :
                return FerraillageTablier2_3Comp(state=state)
        elif name == "Radier":
            if nb_ouvertures == 1:
                return FerraillageRadier1Comp(state=state)
            else :
                return FerraillageRadier2_3Comp(state=state)
        elif name == "Piedroit":
            return FerraillagePiedroit(state=state)
        else:
            print(name," a été cliqué")

class WorkerFactory:
    @staticmethod
    def create_worker(name,state={"Matériau": {},
                "Géométrie": {},
                "Hydraulique": {},
                "Voie portée": {},
                "Chaussée": {},
                "Murs en aile": {},
                "Vérifications": {},
                "Terrains": {},
                "Talus": {}},hash=None):
        if name == "Vérifications":
            return VerificationWorker(state,hash)
        elif name == "Ferraillage":
            return FerraillageWorker(state,hash)
        elif name == "Bilans":
            return BilansWorker(state,hash)

class PlotGraphManager:
    def __init__(self, parent):
        self.parent = parent
        self.prev_name = None

    def plot(self, name):
        self.parent.reset_right_action_check(name)
        self.parent.reset_left_action_check(name)
        if "permanentes" in name and name != self.prev_name:
            print(self.parent.state.data["Bilans"]["Charges permanentes"])
            charges = self.parent.state.data["Bilans"]["Charges permanentes"]["charges"]
            moments = self.parent.state.data["Bilans"]["Charges permanentes"]["moments"]
            shear_forces = self.parent.state.data["Bilans"]["Charges permanentes"]["efforts_tranchants"]
            reactions = self.parent.state.data["Bilans"]["Charges permanentes"]["reactions"]
            normal_forces = self.parent.state.data["Bilans"]["Charges permanentes"]["effort_normaux"]
            self.parent.update_canvas(charges, moments, shear_forces, reactions ,normal_forces)
        # print(self.parent.canvas.charges) 
        if "MF" in name:
            self.parent.canvas.set_mode("moments")
        elif "ET" in name :
            self.parent.canvas.set_mode("shear")
        elif "EN" in name:
            self.parent.canvas.set_mode("normal")     
        elif "SM" in name:
            self.parent.canvas.set_mode("mecanic") 
        self.prev_name = name

class PlotFactory:
    @staticmethod
    def plot_graph(name,canvas):
        if "MF" in name:
            canvas.set_mode("moments")
        elif "ET" in name :
            canvas.set_mode("shear")
        elif "EN" in name:
            canvas.set_mode("normal")     
        elif "SM" in name:
            canvas.set_mode("mecanic")     

class TaskManager:
    def __init__(self, parent):
        self.parent = parent

    def do_task(self, name):
        if name == "Theme":
            self.parent.canvas.toggle_theme()
            icon = QIcon()
            icon_path = "assets/icons-2x/picture-sunset.png" if self.parent.canvas._theme == "light" else "assets/icons-2x/weather-moon.png"
            icon.addFile(icon_path, QSize(), QIcon.Mode.Normal, QIcon.State.Off)
            self.parent.ui.actionTheme.setIcon(icon)
        elif name == "Capture":
            self.parent.canvas.save_image()
        elif name == "Annuler":
            self.parent.canvas.undo_view()
        elif name == "Retablir":
            self.parent.canvas.redo_view()
         
moments_2ouv = {
    (1, 2): {"type": "line", "valeurs":(-330.06, 191.80,-313.68)},
    (2, 3): {"type": "line", "valeurs":(-313.68, 191.80,-330.06)},
    (6, 5): {"type": "poly", "valeurs":(217.51, -131.02, 207.12)},
    (5, 4): {"type": "poly", "valeurs":(207.12, -131.02, 217.51)},
    (6, 1): {"type": "poly", "valeurs":(-120.91, 220.47, -167.49)},
    (4, 3): {"type": "poly", "valeurs":(-120.91, 220.47, -167.49)},
    (5, 2): {"type": "poly", "valeurs":(-16.57, -21.52, -16.95)}
}
shears_2ouv = {
    (1, 2): [(0, 280.9), (3.6/2, 280.9), (3.6/2, -280.9), (3.6, -280.9)],
    (2, 3): [(0, 301), (3.6, 308.6)],
    (6, 5): [(0, 177.8), (3.6/2, 0), (3.6, -291.67)],
    (5, 4): [(0, 177.8), (3.6/2, 0), (3.6, -291.67)],
    (6, 1): [],
    (5, 2): [(0, 179.8), (3.3/2, 0), (3.3, -191.67)],
    (4, 3): [],
}

reactions_2ouv = {
    (1,2):(12.5,-8.3),
    (2,3):(8.3,10.2),
    (6,5):(5.0,-3.5),
    (5,4):(3.5,6.8)
}

normal_2ouv = {
    (6, 1): [(0, -79.8), (3.3, -91.67)],
    (5, 2): [(0, 179.8), (3.3, 191.67)],
    (4, 3): [(0, -79.8), (3.3, -91.67)]
}

charges_2ouv = {
    "charges_lineiques_h":{
        (0, True): (18.0, "UDL"),
        (1, True): (18.0, "UDL"),
        (0, False): (18.0, "p2"),
        (1, False): (18.0, "p2"),
    },
    "charges_lineiques_v":{
        (0,True): (35,20, "q1a", "q1b"),
        #(1, False): (8, 13, "q2a", "q2b"),
        #(2,False): (-9, -12, "q3a", "q3b"),
        #(3,False): (-11, -14, "q4a", "q4b")
    },
    "charges_ponctuelles_h":{(0, True): [(1.5, 25, "P")]}
}

class DalotCanvas(FigureCanvas):
    def __init__(self, parent=None,H= 3.3, L=3.6, nb_ouvertures=2, charges=charges_2ouv, moments=moments_2ouv, shear_forces=shears_2ouv, reactions=reactions_2ouv, normal_forces=normal_2ouv):
        self.fig = Figure()
        super().__init__(self.fig)
        self.ax = self.fig.add_subplot(111)
        self.ax.set_aspect('equal')
        self.ax.set_autoscale_on(False)
        self.setStyleSheet("border:none;")
        self.fig.subplots_adjust(top=1,right=1,bottom=0,left=0)
        self.setParent(parent)

        self.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Expanding)
        self.updateGeometry()

        self._theme = "light"
        self._mode = "void"
        self.bar_color = "black"
        self.current_xlim = None
        self.current_ylim = None
        
        self.H = H
        self.L = L
        self.nb_ouvertures = nb_ouvertures
        self.moments = moments
        self.shear_forces = shear_forces
        self.normal_forces = normal_forces
        self.reactions = reactions
        self.charges = charges

        self._pan_active = False
        self._last_mouse_pos = None
        self._history = []
        self._redo_stack = []
        self._save_view()

        self.plot_dalot()
        self.apply_theme()

        self.mpl_connect("scroll_event", self.zoom)
        self.mpl_connect("button_press_event", self.start_pan)
        self.mpl_connect("motion_notify_event", self.pan)
        self.mpl_connect("button_release_event", self.end_pan)
    
    def resizeEvent(self, event):
        super().resizeEvent(event)
        self.apply_settings_view()
        self.zoom_out_70()
       
    def _save_view(self):
        self._history.append((self.ax.get_xlim(),self.ax.get_ylim))
        if len(self._history) > 50 :
            self._history.pop(0)
        self._redo_stack.clear()
    
    def save_image(self):
        file_path, _ = QFileDialog.getSaveFileName(self,"Enregistrer l'image","Capture","PNG Files(*.png)")
        if file_path:
            self.fig.savefig(file_path)
    
    def undo_view(self):
        if len(self._history) > 1 :
            current = self._history.pop()
            self._redo_stack.append(current)
            xlim, ylim = self._history[-1]
            self.ax.set_xlim(xlim)
            self.ax.set_ylim(ylim)
            self.draw()
            
    def redo_view(self):
        if self._redo_stack :
            view = self._redo_stack.pop()
            self._history.append(view)
            xlim, ylim = view
            self.ax.set_xlim(xlim)
            self.ax.set_ylim(ylim)
            self.draw()
    
    def apply_settings_view(self):
        w = self.width()
        h = self.height()
        
        drawing_width = self.nb_ouvertures * self.L
        drawing_height = self.H
        
        aspect_canvas = w/h
        aspect_drawing = drawing_width/drawing_height
        
        if aspect_canvas > aspect_drawing :
            scale = h/drawing_height
            display_width = w/scale
            margin_x = (display_width-drawing_width)/2   
            xlim = (-margin_x, drawing_width + margin_x)
            ylim = (0,drawing_height)                                                                                                                               
        else:
            scale = w/drawing_width
            display_height = h/scale
            margin_y = (display_height - drawing_height)/2 
            xlim = (0, drawing_width)
            ylim = (-margin_y, drawing_height + margin_y)
        self.ax.set_xlim(*xlim)
        self.ax.set_ylim(*ylim)
        self.ax.set_aspect('auto')
        self.ax.figure.canvas.draw_idle()
    
    def apply_theme(self,is_changing_theme=None):
        if self._theme == "light":
            self.ax.set_facecolor("white")
            self.fig.patch.set_facecolor("white")
            self.ax.grid(True, color="black", linestyle="--", linewidth=0.5)
            self.bar_color = "black"
        else:
            self.ax.set_facecolor("black")
            self.fig.patch.set_facecolor("black")
            self.ax.grid(True, color="white", linestyle="--", linewidth=0.5)
            self.bar_color = "white"
        self.ax.tick_params(left=False, bottom=False, labelleft=False, labelbottom=False)
        self.draw()
        if is_changing_theme:
            self.apply_settings_view()
            if self.current_xlim and self.current_ylim:
                self.ax.set_xlim(self.current_xlim)
                self.ax.set_ylim(self.current_ylim)


    def toggle_theme(self):
        self._theme = "dark" if self._theme == "light" else "light"
        self.bar_color = "white" if self._theme == "dark" else "black"
        self.plot_dalot(is_changing_theme = True)

    def set_mode(self, mode, scale=None):
        self._mode = mode
        self.plot_dalot(scale=scale)

    def zoom(self, event):
        base_scale = 1.2
        xdata, ydata = event.xdata, event.ydata
        if xdata is None or ydata is None:
            return
        scale = 1 / base_scale if event.button == 'up' else base_scale
        xlim = self.ax.get_xlim()
        ylim = self.ax.get_ylim()
        new_xlim = [xdata - (xdata - xlim[0]) * scale, xdata + (xlim[1] - xdata) * scale]
        new_ylim = [ydata - (ydata - ylim[0]) * scale, ydata + (ylim[1] - ydata) * scale]
        self.current_xlim = new_xlim
        self.current_ylim = new_ylim
        self.ax.set_xlim(new_xlim)
        self.ax.set_ylim(new_ylim)
        self.draw()
    
    def zoom_out_70(self, is_changing_theme=None):
        zoom_out_factor = 0.58
        x0,x1 = self.ax.get_xlim()
        y0,y1 = self.ax.get_ylim()
        x_center = (x0 + x1)/2
        y_center = (y0 + y1)/2
        width = (x1 - x0)/zoom_out_factor
        height = (y1 - y0)/zoom_out_factor
        if not is_changing_theme :
            self.current_xlim = [x_center - width/2, x_center + width/2]
            self.current_ylim = [y_center - height/2, y_center + height/2]
        self.ax.set_xlim(x_center - width/2, x_center + width/2)
        self.ax.set_ylim(y_center - height/2, y_center + height/2)
        self.draw_idle()

    def start_pan(self, event):
        if event.button == 1:
            self._pan_active = True
            self._last_mouse_pos = (event.x, event.y)

    def pan(self, event):
        if not self._pan_active or self._last_mouse_pos is None:
            return
        dx = event.x - self._last_mouse_pos[0]
        dy = event.y - self._last_mouse_pos[1]
        self._last_mouse_pos = (event.x, event.y)
        xlim = self.ax.get_xlim()
        ylim = self.ax.get_ylim()
        dx_unit = -dx / self.width() * (xlim[1] - xlim[0])
        dy_unit = -dy / self.height() * (ylim[1] - ylim[0])
        self.current_xlim = [xlim[0] + dx_unit, xlim[1] + dx_unit]
        self.current_ylim = [ylim[0] + dy_unit, ylim[1] + dy_unit]
        self.ax.set_xlim(xlim[0] + dx_unit, xlim[1] + dx_unit)
        self.ax.set_ylim(ylim[0] + dy_unit, ylim[1] + dy_unit)
        self.draw()

    def end_pan(self, event):
        self._pan_active = False
        self._last_mouse_pos = None


    def transform_to_global(p1, p2, x_local, y_local):
        dx, dy = p2[0] - p1[0], p2[1] - p1[1]
        L = np.hypot(dx, dy)
        cos_t, sin_t = dx/L, dy/L
        
        xg = p1[0] + x_local * cos_t - y_local * sin_t
        yg = p1[1] +  x_local * sin_t + y_local * cos_t
        return xg, yg
    
    def plot_dalot(self,is_changing_theme = None, scale=None):
        self.ax.clear()
        self.ax.set_aspect('equal')
        nodes = {}
        if self.nb_ouvertures == 1:
            nodes = {
                1: (0, self.H), 2: (self.L, self.H), 3: (self.L, 0), 4: (0, 0)
            }
            
        elif self.nb_ouvertures == 2:
            nodes = {
                1: (0, self.H), 2: (self.L, self.H), 3: (2*self.L, self.H),
                4: (2*self.L, 0), 5: (self.L, 0), 6: (0, 0)
            }

        elif self.nb_ouvertures == 3:
            nodes = {
                1: (0, self.H), 2: (self.L, self.H), 3: (2*self.L, self.H), 4: (3*self.L, self.H),
                5: (3*self.L, 0), 6:(2*self.L,0), 7:(self.L,0), 8: (0, 0)
            }

        if self._mode == "structure":
            self.plot_cadre(nodes)
            self.apply_settings_view()
            self.zoom_out_70(is_changing_theme)

        if self._mode == "moments":
            self.plot_cadre(nodes)
            self.plot_moments(self.moments,nodes,scale)
            self.zoom_out_70(is_changing_theme)
        elif self._mode == "shear":
            self.plot_cadre(nodes)
            self.plot_shear_or_normal(self.shear_forces,nodes,scale)
            self.zoom_out_70(is_changing_theme)
        elif self._mode == "reactions":
            self.plot_cadre(nodes)
            self.plot_reactions(self.reactions,nodes)
            self.zoom_out_70(is_changing_theme)
        elif self._mode == "normal":
            self.plot_cadre(nodes)
            self.plot_shear_or_normal(self.normal_forces,nodes,scale)
            self.zoom_out_70(is_changing_theme)
        elif self._mode == "deflection":
            self.plot_cadre(nodes)
            self.plot_parabolic(nodes, kind="deflection")
            self.zoom_out_70(is_changing_theme)
        elif self._mode == "mecanic":
            self.plot_cadre(nodes)
            self.plot_loads(self.charges)
            self.zoom_out_70(is_changing_theme)

        self.apply_theme(is_changing_theme)

    def plot_cadre(self,nodes):
        if self.nb_ouvertures == 1:
            for i, j in [(1,2),(2,3),(3,4),(4,1)]:
                self.ax.plot([nodes[i][0], nodes[j][0]], [nodes[i][1], nodes[j][1]], linewidth=2, color=self.bar_color)
            
        elif self.nb_ouvertures == 2:
            for i, j in [(1,2),(2,3),(2,5),(3,4),(4,5),(5,6),(6,1)]:
                self.ax.plot([nodes[i][0], nodes[j][0]], [nodes[i][1], nodes[j][1]], linewidth=2, color=self.bar_color)
                
        elif self.nb_ouvertures == 3:
            for i, j in [(1,2),(2,3),(2,7),(3,4),(3,6),(4,5),(5,6),(6,7),(7,8),(8,1)]:
                self.ax.plot([nodes[i][0], nodes[j][0]], [nodes[i][1], nodes[j][1]], linewidth=2, color=self.bar_color)
            
        for i in nodes:
            self.draw_support(nodes[i])
    
    def draw_support(self, pos):
        x, y = pos
        tri = Polygon([[x-0.1, y-0.2], [x+0.1, y-0.2], [x, y-0.01]],
                      closed=True,
                      edgecolor='white' if self._theme == 'dark' else 'black',
                      facecolor='gray' if self._theme == 'dark' else 'black')
        self.ax.add_patch(tri)

    def plot_moments(self, data, nodes, scale=None):
        if scale is None:
            scale = 1/300
        for (i, j), info in data.items():
            type_courbe = info["type"]
            valeurs = info["valeurs"]

            start = np.array(nodes[i])
            end = np.array(nodes[j])
            vec = end - start
            is_vertical = start[0] == end [0]
            if is_vertical:
                color = "purple" if self._theme == "light" else "orange"
            else:
                color = "green" if self._theme == "light" else "pink"
            L_loc = np.linalg.norm(vec)
            t = vec / L_loc
            n = np.array([-t[1], t[0]])
            x_vals, y_vals = [], []
            # Gérer les cas 3 ou 4 points
            if len(valeurs) == 3:
                # Si "positions" est défini, utiliser pour la valeur centrale
                if "positions" in info and len(info["positions"]) == 1:
                    mid_pos = info["positions"][0]
                else:
                    mid_pos = L_loc / 2
                x_vals = np.array([0, mid_pos, L_loc],dtype=float)
                y_vals = np.array(valeurs,dtype=float)
            elif len(valeurs) == 4 and "positions" in info:
                pos1, pos2 = info["positions"]
                x_vals = np.array([0, pos1, pos2, L_loc],dtype=float)
                y_vals = np.array(valeurs,dtype=float)
            else:
                continue

            # Tracer courbe
            if type_courbe == 'poly':
                deg = min(len(x_vals) - 1, 3)
                coeffs = np.polyfit(x_vals, y_vals, len(x_vals)-1)  # degré 2 pour 3 points, degré 3 pour 4
                f = np.poly1d(coeffs)
                x_dense = np.linspace(0, L_loc, 300)
                y_dense = f(x_dense)
            else:
                x_dense = np.sort(np.unique(np.concatenate((np.linspace(0, L_loc, 200), x_vals))))
                y_dense = np.interp(x_dense, x_vals, y_vals)

            base_pts = [start + x * t for x in x_dense]
            courbe_pts = [bp + y * scale * n for bp, y in zip(base_pts, y_dense)]
            poly = base_pts + courbe_pts[::-1]
            self.ax.fill([p[0] for p in poly], [p[1] for p in poly], color=color, hatch='//', alpha=0.5)
            self.ax.plot([p[0] for p in courbe_pts], [p[1] for p in courbe_pts], color=color, lw=1.5)

            for x0, y0 in zip(x_vals, y_vals):
                pt = start + x0 * t + y0 * scale * n
                self.ax.text(pt[0] + 0.05, pt[1] + 0.05, f"{y0:.1f}", fontsize=7, color=color)

        self.apply_settings_view()

    def plot_shear_or_normal(self, data, nodes, scale=None):
        if scale is None:
            scale = 1/500

        for (i, j), valeurs in data.items():
            if not valeurs:
                continue

            start = np.array(nodes[i])
            end = np.array(nodes[j])
            dxdy = end - start
            L_loc = np.linalg.norm(dxdy)
            t = dxdy / L_loc
            n = np.array([-t[1], t[0]])

            is_vertical = start[0] == end [0]
            if is_vertical:
                color = "purple" if self._theme == "light" else "orange"
            else:
                color = "green" if self._theme == "light" else "pink"

            # Trier selon position
            valeurs = sorted(valeurs, key=lambda x: x[0])

            s_vals = [pt[0] for pt in valeurs]
            v_vals = [pt[1] for pt in valeurs]
            
            s_vals = np.array(s_vals, dtype="float")
            v_vals = np.array(v_vals, dtype="float")

            x_dense = np.linspace(s_vals[0],s_vals[-1],15)
            v_dense = np.interp(x_dense, s_vals, v_vals)
            
            base_pts = [start + s*t for s in x_dense]
            courbe_pts = [bp + v*n*scale for bp, v in zip(base_pts, v_dense)]
            # courbe_pts = [pt + V_func(s)*0.01*n for s, pt in zip(s_vals, base_pts)]

            # Remplissage
            poly = base_pts + courbe_pts[::-1]
            self.ax.fill([p[0] for p in poly], [p[1] for p in poly], color=color, alpha=0.5)

            # Courbe
            self.ax.plot([p[0] for p in courbe_pts], [p[1] for p in courbe_pts], color=color, lw=1.5)

            # Hachures
            for bp, cp in zip(base_pts, courbe_pts):
                self.ax.plot([bp[0], cp[0]], [bp[1], cp[1]], color=color, lw=1.2)

            # Valeurs numériques
            for s, v in valeurs:
                pt = start + s*t + v*n*scale
                self.ax.text(pt[0]+0.05, pt[1]+0.05, f"{v:.2f}", fontsize=7, color=color)
        self.apply_settings_view()
     
    def plot_internal_forces(self, data, nodes, force, scale=None):
        if scale is None :
            if force == 'moments':
                scale = 1/300
            else:
                scale = 1/500
        for (i, j), info in data.items():
            f = info["func"]
            xmax = info.get("xmax")
            xi, yi = nodes[i]
            xj, yj = nodes[j]
            Lij = np.hypot(xj - xi, yj - yi)
            color = None
            is_vertical = xi == xj
            if is_vertical:
                color = "purple" if self._theme == "light" else "orange"
            else:
                color = "green" if self._theme == "light" else "pink"

            x_local = np.linspace(0, Lij, 10)
            idx = 0
            if xmax is not None:
                if xmax in x_local:
                    idx = np.where(x_local == xmax)[0][0]
                else:
                    idx = np.searchsorted(x_local, xmax)
                    x_local = np.insert(x_local, idx, xmax)
                
            y_local = f(x_local) * scale

            dx, dy = xj - xi, yj - yi
            ux, uy = dx / Lij, dy / Lij
            nx, ny = -uy, ux

            x_global = xi + x_local * ux + y_local * nx
            y_global = yi + x_local * uy + y_local * ny

            self.ax.plot(x_global, y_global, color=color, zorder=2)

            x0 = xi + x_local * ux
            y0 = yi + x_local * uy

            hatch = None
            if force == 'moments':
                hatch = "//"
            elif is_vertical:
                hatch = "-"
            else:
                hatch = "||"
            # Tracer la surface entre la courbe et la barre
            for k in range(len(x0) - 1):
                poly_x = [x0[k], x0[k+1], x_global[k+1], x_global[k]]
                poly_y = [y0[k], y0[k+1], y_global[k+1], y_global[k]]
                self.ax.fill(poly_x, poly_y, color=color, alpha=0.5, hatch=hatch, linewidth=0)

            # Annotations
            y_vals = f(x_local)
            points = [(0, f(0)), (Lij, f(Lij)), (x_local[idx], y_vals[idx])] if force == "moments" else [(0, f(0)), (Lij, f(Lij))]

            for xpt, ypt in points:
                xg = xi + xpt * ux + ypt * scale * nx
                yg = yi + xpt * uy + ypt * scale * ny
                self.ax.annotate(f"{ypt:.1f}", (xg, yg), textcoords="offset points", xytext=(0,5), ha='center',color=color, fontsize=8)
        
    def plot_reactions(self, data, nodes):
        node_reactions = {}
        for (i,j),(r1,r2) in data.items():
            node_reactions[i] = node_reactions.get(i,0) + r1
            node_reactions[j] = node_reactions.get(j,0) + r2
            
        for k, val in node_reactions.items():
            if abs(val)< 1e-3 : 
                continue
            x,y = nodes[k]
            direction = 1 if val > 0 else -1
            self.ax.arrow(x, y, 0, 0.4*direction, head_width=0.1, head_length=0.15, fc='red',ec='red')
            self.ax.text(x + 0.1, y + 0.45 * direction, f"R{k} = {val:.2f}", color='red', fontsize=8)
        self.apply_settings_view()
    
    def plot_loads(self,data):
        scale = 0.016  # échelle pour les charges
        h_fleche = 1.2  # hauteur des flèches ponctuelles
        h_charge_lineique = 0.6
        color_h = "green" if self._theme == "light" else "pink"
        color_v = "purple" if self._theme == "light" else "orange"
        color_p = "red" if self._theme == "light" else "lime"
        # Charges linéiques horizontales
        for cle, (val, label) in data["charges_lineiques_h"].items():
            i, haut = cle  # i = cellule, haut=True si en haut
            x0 = i * self.L 
            y_ref = self.H if haut else 0
            sens = 1 if haut else -1
            # y_val = y_ref + sens * float(val) * scale
            y_val = y_ref + sens * (0.2 + h_charge_lineique)
            y_val = float(y_val)

            x_vals = np.linspace(x0, x0 + self.L, 7)
            x_vals = np.array(x_vals,dtype='float')
            for xi in x_vals:
                self.ax.arrow(xi, y_val, 0, -sens * (0.2 + h_charge_lineique - 0.1), head_width=0.1, head_length=0.1, fc=color_h, ec=color_h)

            self.ax.fill_between([x0, x0 + self.L], y_ref, y_val, color=color_h, alpha=0.5)
            self.ax.text(x0 + self.L / 2, y_val + 0.3 * sens, f"{label} = {val} kN/m²", ha='center', color=color_h,fontsize=8)

        # Charges linéiques verticales
        for cle, (val1, val2, label1, label2) in data["charges_lineiques_v"].items():
            i, gauche = cle
            x_ref = i * self.L #if gauche else (i + 1) * L
            y_vals = np.linspace(0, self.H, 50)
            sens = -1 if gauche else 1
            x_vals = x_ref + sens * np.linspace(val1, val2, len(y_vals)) * scale

            self.ax.fill_betweenx(y_vals, x_ref, x_vals, color=color_v, alpha=0.5)
            arrow_ys = np.linspace(0.5, self.H - 0.5, 5)
            for y in arrow_ys:
                val_arrow = val1 + (val2 - val1) * y / self.H
                x_tip = x_ref + sens * val_arrow * scale
                self.ax.arrow(x_tip, y, (-sens) * (val_arrow * scale - 0.1), 0, head_width=0.1, head_length=0.1, fc=color_v, ec=color_v)
                self.ax.text(x_vals[0] + 0.3 * sens, 0.2, f"{label1} = {val1} kN/m²", color=color_v,fontsize=8)
            self.ax.text(x_vals[-1] + 0.3 * sens, self.H - 0.2, f"{label2} = {val2} kN/m²", color=color_v,fontsize=8)

        # Forces ponctuelles
        for cle, liste in data["charges_ponctuelles_h"].items():
            i, haut = cle
            x0 = i * self.L
            y = self.H if haut else 0
            sens = 1 if haut else -1

            for pos, val, label in liste:
                x = x0 + pos
                y_text = y + sens * (h_fleche + 0.2)
                self.ax.arrow(x, y + sens * (0.2+h_fleche), 0, -sens * h_fleche, head_width=0.15, head_length=0.2, fc=color_p, ec=color_p)
                self.ax.text(x, y_text, f"{label} = {val} kN", color=color_p, ha='center',fontsize=8)
        self.apply_settings_view()
             
    def plot_parabolic(self, nodes, kind="shear"):
        settings = {
            "shear": (0.25, "purple", "\\\\"),
            "deflection": (0.2, "blue", "..")
        }
        amp, color, hatch = settings[kind]

        def parabolic(ax, start, end, vertical=False):
            x0, y0 = start
            x1, y1 = end
            if vertical:
                y = np.linspace(y0, y1, 100)
                m = amp * (1 - ((y - (y0 + y1)/2)/(y1 - y0)*2)**2)
                ax.plot(x0 + m, y, color=color)
                ax.fill_betweenx(y, x0, x0 + m, color=color, alpha=0.3, hatch=hatch)
            else:
                x = np.linspace(x0, x1, 100)
                m = amp * (1 - ((x - (x0 + x1)/2)/(x1 - x0)*2)**2)
                ax.plot(x, y0 + m, color=color)
                ax.fill_between(x, y0, y0 + m, color=color, alpha=0.3, hatch=hatch)

        for i, j in [(1, 2), (2, 3), (1, 6), (2, 5), (3, 4), (6, 5), (5, 4)]:
            vertical = nodes[i][0] == nodes[j][0]
            parabolic(self.ax, nodes[i], nodes[j], vertical)
        self.apply_settings_view()

class DalotProjectWindow(QMainWindow):
    def __init__(self,state: ProjetState,is_new_project=True):
        super().__init__()
        self.ui = Ui_MainWindow()
        self.ui.setupUi(self)
        self.setStatusBar(None)
        self.rightToolBarActions = {}
        self.leftToolBarActions = {}
        self.prev_graph_group = None
        self.state = state
        self.is_new_project = is_new_project
        self.dialog_manager = InputDialogManager(self)
        self.plot_graph_manager = PlotGraphManager(self)
        self.threadpool = QThreadPool.globalInstance()
        self.result_dialog_manager = OutputDialogManager(
            self,
            self.threadpool
        )
        self.task_manager = TaskManager(self)
        
        self.canvas = DalotCanvas(self)
        self.canvas_worker = None

        self.ui.layoutDessin.setContentsMargins(0,0,0,0)
        self.ui.layoutDessin.setSpacing(0)
        
        self.bottom_layout = QHBoxLayout()
        self.bottom_layout.setContentsMargins(5,5,5,5)
        self.bottom_layout.setSpacing(10)
        
        self.label_bottom = QLabel("Zone de dessin")
        self.label_bottom.setFixedWidth(170)
        self.label_bottom.setFixedHeight(18)
        self.bottom_progress_bar = QProgressBar()
        self.bottom_progress_bar.setRange(0,0)
        self.bottom_progress_bar.setTextVisible(False)
        self.bottom_progress_bar.setVisible(False)
        self.bottom_progress_bar.setFixedHeight(18)
        self.bottom_progress_bar.setMaximumWidth(250)
        self.bottom_progress_bar.setMinimumWidth(150)
        
        # self.label_bottom.setSizePolicy(QLabel().sizePolicy().Fixed,QLabel().sizePolicy().Preferred)
        # self.bottom_progress_bar.setSizePolicy(self.bottom_progress_bar.sizePolicy().Fixed,self.bottom_progress_bar.sizePolicy().Preferred)
        self.bottom_layout.addWidget(self.label_bottom)
        self.bottom_layout.addWidget(self.bottom_progress_bar)
        self.bottom_layout.addStretch()
        self.bottom_widget = QWidget()
        self.bottom_widget.setLayout(self.bottom_layout)
        self.ui.layoutDessin.addWidget(self.canvas)
        self.ui.layoutDessin.addWidget(self.bottom_widget, alignment=Qt.AlignmentFlag.AlignBottom)
        self.ui.centralwidget.setLayout(self.ui.layoutDessin)
        self.setCentralWidget(self.ui.centralwidget)
        
        
        self.container_right_toolbar = QWidget()
        self.container_right_toolbar.setMinimumWidth(self.ui.toolBar_3.sizeHint().width())
        layout = QVBoxLayout(self.container_right_toolbar)
        layout.setAlignment(Qt.AlignmentFlag.AlignLeft)
        layout.setContentsMargins(5,0,5,0)
        layout.setSpacing(5)
        for action in self.ui.toolBar_3.actions():
            action.setCheckable(True)
            btn = QToolButton()
            btn.setDefaultAction(action)
            btn.setToolButtonStyle(Qt.ToolButtonStyle.ToolButtonTextBesideIcon)
            btn.setStyleSheet("""
                QToolButton {
                    background: transparent;
                    border: none;
                    text-align: left;
                    width: 100%;
                    padding: 2px 0px;
                }
                QToolButton:hover {
                    background: #e0e0e0;
                }
                QToolButton:pressed {
                    background: #d0d0d0;
                }
                QToolButton:checked {
                    background: #d0d0d0;
                    font-weight:bold;
                }
                QToolButton:checked:hover {
                    background: #c0c0c0;
                }
            """)
            btn.setMinimumWidth(150)
            if action.text() in ["Tablier","Piedroit","Radier"]:
                btn.setIconSize(QSize(15, 15))
                if action.text() == "Piedroit":
                    action.setIconText("     Piedroit")
                    btn.setStyleSheet("""
                        QToolButton {
                            background: transparent;
                            border: none;
                            text-align: left;
                            width: 100%;
                            padding: 2px 0px;
                            padding-left: 30px;
                        }
                        QToolButton:hover {
                            background: #e0e0e0;
                        }
                        QToolButton:pressed {
                            background: #d0d0d0;
                        }
                        QToolButton:checked {
                            background: #d0d0d0;
                            font-weight:bold;
                        }
                        QToolButton:checked:hover {
                            background: #c0c0c0;
                        }
                    """)
                else:
                    btn.setStyleSheet("""
                        QToolButton {
                            background: transparent;
                            border: none;
                            text-align: left;
                            width: 100%;
                            padding: 2px 0px;
                            padding-left: 25px;
                        }
                        QToolButton:hover {
                            background: #e0e0e0;
                        }
                        QToolButton:pressed {
                            background: #d0d0d0;
                        }
                        QToolButton:checked {
                            background: #d0d0d0;
                            font-weight:bold;
                        }
                        QToolButton:checked:hover {
                            background: #c0c0c0;
                        }
                    """)
            layout.addWidget(btn)
            if action.text() in ["Tablier","Radier","Piedroit"]:
                print(action.text())
                action.triggered.connect(lambda _, n = action.text(): self.result_dialog_manager.open_result_dialog(section=n))
            else:
                action.triggered.connect(lambda _, n = action.text(): self.dialog_manager.open_dialog(n))
            self.ui.toolBar_3.removeAction(action)
            self.rightToolBarActions[action.text()] = action
            
        self.ui.toolBar_3.addWidget(self.container_right_toolbar)
        
        self.container_left_toolbar = QWidget()
        self.container_left_toolbar.setMinimumWidth(self.ui.toolBar_2.sizeHint().width())
        layout_left_toolbar = QVBoxLayout(self.container_left_toolbar)
        layout_left_toolbar.setAlignment(Qt.AlignmentFlag.AlignLeft)
        layout_left_toolbar.setContentsMargins(5,0,5,0)
        layout_left_toolbar.setSpacing(4)
        for action in self.ui.toolBar_2.actions():
            action.setCheckable(True)
            btn = QToolButton()
            btn.setDefaultAction(action)
            btn.setToolButtonStyle(Qt.ToolButtonStyle.ToolButtonTextBesideIcon)
            btn.setStyleSheet("""
                QToolButton {
                    background: transparent;
                    border: none;
                    text-align: left;
                    width: 100%;
                }
            """)
            btn.setMinimumWidth(220)
            if action.text() in ["Moments fléchissants","Efforts tranchants","Efforts normaux"]:
                    btn.setStyleSheet("""
                        QToolButton {
                            background: transparent;
                            border: none;
                            text-align: left;
                            width: 100%;
                            padding-left: 25px;
                        }
                    """)
            elif "ELU" in action.text() or "ELS" in action.text() or "UDL" in action.text() or "TS" in action.text() or "permanentes" in action.text():
                if "SM" in action.text():
                    btn.setIconSize(QSize(18, 18))
                else:
                    btn.setIconSize(QSize(9, 9))
                btn.setStyleSheet("""
                        QToolButton {
                            background: transparent;
                            border: none;
                            text-align: left;
                            width: 100%;
                            padding-left: 45px;
                        }
                        QToolButton:hover {
                            background: #e0e0e0;
                        }
                        QToolButton:pressed {
                            background: #d0d0d0;
                        }
                        QToolButton:checked {
                            background: #d0d0d0;
                            font-weight:bold;
                        }
                        QToolButton:checked:hover {
                            background: #c0c0c0;
                        }
                    """)
                action.triggered.connect(lambda _, n = action.text(): self.plot_graph(n))
            layout_left_toolbar.addWidget(btn)
            self.ui.toolBar_2.removeAction(action)
            self.leftToolBarActions[action.text()] = action
            
        self.ui.toolBar_2.addWidget(self.container_left_toolbar)
        
        for action in self.ui.toolBar.actions():
            action.triggered.connect(lambda _, n = action.text(): self.task_manager.do_task(n))
         
        self.show()
        if self.is_new_project:
            self.dialog_manager.start()
            self.update_canvas_()
        self.is_new_project = False 
        
    def reset_right_action_check(self, current):
        for name, action in self.rightToolBarActions.items():
            action.setChecked(name == current)
            
    def reset_left_action_check(self, current):
        for name, action in self.leftToolBarActions.items():
            action.setChecked(name == current)

    def update_draw_canvas(self,charges, moments, shear_forces, reactions=None ,normal_forces=None):
        et, er, ep = self.state.data["Géométrie"].get("epaisseur_tablier"),self.state.data["Géométrie"].get("epaisseur_radier"),self.state.data["Géométrie"].get("epaisseur_piedroit")
        L, H = self.state.data["Géométrie"].get("largeur_ouverture") + ep, self.state.data["Géométrie"].get("hauteur_ouverture") + et/2 + er/2
        self.canvas.nb_ouvertures = self.state.data["Géométrie"].get("nombre_ouvertures")
        self.canvas.H = H
        self.canvas.L = L
        self.canvas.charges = charges
        self.canvas.moments = moments
        self.canvas.shear_forces = shear_forces
        # self.canvas.reactions = reactions
        self.canvas.normal_forces = normal_forces
      
    def cal_bilans(self):
            nb_ouvertures = self.state.data["Géométrie"].get("nombre_ouvertures")
            et, er, ep = self.state.data["Géométrie"].get("epaisseur_tablier"),self.state.data["Géométrie"].get("epaisseur_radier"),self.state.data["Géométrie"].get("epaisseur_piedroit")
            donnees_sol_remblai = {
                'phi': self.state.data["Terrains"].get("angle_frottement_remblai"),
                'gamma': self.state.data["Terrains"].get("poids_volumique_remblai"),
                'type_sol': self.state.data["Terrains"].get("type_sol_remblai"),
                'hauteur': self.state.data["Chaussée"].get("hauteur_remblai")
            }
            l, h = self.state.data["Géométrie"].get("largeur_ouverture") , self.state.data["Géométrie"].get("hauteur_ouverture") 
            lr = self.state.data["Chaussée"].get("largeur_chaussee")
            bilans = {}
            if nb_ouvertures == 1:
                bilans = bilans_1comp(et,er,ep,l,h,lr,donnees_sol_remblai)
            elif nb_ouvertures == 2 :
                bilans = bilans_2comp(et,er,ep,l,h,lr,donnees_sol_remblai)
            self.state.update("Bilans",bilans)
        
    # def calc_ferraillage(self):
    #         nb_ouvertures = self.state.data["Géométrie"].get("nombre_ouvertures")
    #         et, er, ep = self.state.data["Géométrie"].get("epaisseur_tablier"),self.state.data["Géométrie"].get("epaisseur_radier"),self.state.data["Géométrie"].get("epaisseur_piedroit")
    #         l, h = self.state.data["Géométrie"].get("largeur_ouverture") , self.state.data["Géométrie"].get("hauteur_ouverture") 
    #         bilans = self.state.data.get("Bilans")
    #         bilans_elu = bilans["Comb. ELU"]
    #         bilans_els = bilans["Comb. ELS"]
    #         if nb_ouvertures == 1:
    #             MEd_t_tr = abs(bilans_elu["moments"][(1,2)]["valeurs"][1])
    #             Mser_t_tr= abs(bilans_els["moments"][(1,2)]["valeurs"][1])
    #             MEd_t_a= max( abs(bilans_elu["moments"][(1,2)]["valeurs"][0]), abs(bilans_elu["moments"][(1,2)]["valeurs"][2]) )
    #             Mser_t_a= max( abs(bilans_els["moments"][(1,2)]["valeurs"][0]), abs(bilans_els["moments"][(1,2)]["valeurs"][2]) )
    #             MEd_r_tr= abs(bilans_elu["moments"][(4,3)]["valeurs"][1])
    #             Mser_r_tr= abs(bilans_els["moments"][(4,3)]["valeurs"][1])
    #             MEd_r_a= max( abs(bilans_elu["moments"][(4,3)]["valeurs"][0]), abs(bilans_elu["moments"][(4,3)]["valeurs"][2]) )
    #             Mser_r_a= max( abs(bilans_els["moments"][(4,3)]["valeurs"][0]), abs(bilans_els["moments"][(4,3)]["valeurs"][2]) )
    #             MEd_p_a = max( abs(bilans_elu["moments"][(4,1)]["valeurs"][0]), abs(bilans_elu["moments"][(4,1)]["valeurs"][-1]), abs(bilans_elu["moments"][(3,2)]["valeurs"][0]), abs(bilans_elu["moments"][(3,2)]["valeurs"][-1]) )
    #             Mser_p_a = max( abs(bilans_els["moments"][(4,1)]["valeurs"][0]), abs(bilans_els["moments"][(4,1)]["valeurs"][-1]), abs(bilans_els["moments"][(3,2)]["valeurs"][0]), abs(bilans_els["moments"][(3,2)]["valeurs"][-1]) )
    #             MEd_p_tr = max(abs(bilans_elu["moments"][(4,1)]["valeurs"][1]), abs(bilans_elu["moments"][(3,2)]["valeurs"][1]))
    #             Mser_p_tr= max(abs(bilans_els["moments"][(4,1)]["valeurs"][1]), abs(bilans_els["moments"][(3,2)]["valeurs"][1]))
    #             NEd_p = max((y for x in bilans_elu["effort_normaux"].values() for y in x), key=lambda x : abs(x[1]))[1]
    #             Nser_p = max((y for x in bilans_els["effort_normaux"].values() for y in x), key=lambda x : abs(x[1]))[1]
    #         elif nb_ouvertures == 2 :
    #             MEd_t_tr = max(abs(bilans_elu["moments"][(1,2)]["valeurs"][1]),abs(bilans_elu["moments"][(2,3)]["valeurs"][1]))
    #             Mser_t_tr= max(abs(bilans_els["moments"][(1,2)]["valeurs"][1]),abs(bilans_els["moments"][(2,3)]["valeurs"][1]))
    #             MEd_t_a= max( abs(bilans_elu["moments"][(1,2)]["valeurs"][0]), abs(bilans_elu["moments"][(1,2)]["valeurs"][-1]), abs(bilans_elu["moments"][(2,3)]["valeurs"][0]), abs(bilans_elu["moments"][(2,3)]["valeurs"][-1]) )
    #             Mser_t_a= max( abs(bilans_els["moments"][(1,2)]["valeurs"][0]), abs(bilans_els["moments"][(1,2)]["valeurs"][-1]), abs(bilans_els["moments"][(2,3)]["valeurs"][0]), abs(bilans_els["moments"][(2,3)]["valeurs"][-1]) )
    #             MEd_r_tr= max(abs(bilans_elu["moments"][(6,5)]["valeurs"][1]),abs(bilans_elu["moments"][(5,4)]["valeurs"][1]))
    #             Mser_r_tr= max(abs(bilans_els["moments"][(6,5)]["valeurs"][1]),abs(bilans_els["moments"][(5,4)]["valeurs"][1]))
    #             MEd_r_a= max( abs(bilans_elu["moments"][(6,5)]["valeurs"][0]), abs(bilans_elu["moments"][(6,5)]["valeurs"][-1]), abs(bilans_elu["moments"][(5,4)]["valeurs"][0]), abs(bilans_elu["moments"][(5,4)]["valeurs"][-1]) )
    #             Mser_r_a= max( abs(bilans_els["moments"][(6,5)]["valeurs"][0]), abs(bilans_els["moments"][(6,5)]["valeurs"][-1]), abs(bilans_els["moments"][(5,4)]["valeurs"][0]), abs(bilans_els["moments"][(5,4)]["valeurs"][-1]) )
    #             MEd_p_a = max( abs(bilans_elu["moments"][(6,1)]["valeurs"][0]), abs(bilans_elu["moments"][(6,1)]["valeurs"][-1]), abs(bilans_elu["moments"][(5,2)]["valeurs"][0]), abs(bilans_elu["moments"][(5,2)]["valeurs"][-1]), abs(bilans_elu["moments"][(4,3)]["valeurs"][0]), abs(bilans_elu["moments"][(4,3)]["valeurs"][-1]))
    #             Mser_p_a = max( abs(bilans_els["moments"][(6,1)]["valeurs"][0]), abs(bilans_els["moments"][(6,1)]["valeurs"][-1]), abs(bilans_els["moments"][(5,2)]["valeurs"][0]), abs(bilans_els["moments"][(5,2)]["valeurs"][-1]), abs(bilans_els["moments"][(4,3)]["valeurs"][0]), abs(bilans_els["moments"][(4,3)]["valeurs"][-1]))
    #             MEd_p_tr = max(abs(bilans_elu["moments"][(6,1)]["valeurs"][1]), abs(bilans_elu["moments"][(5,2)]["valeurs"][1]), abs(bilans_elu["moments"][(4,3)]["valeurs"][1]))
    #             Mser_p_tr= max(abs(bilans_els["moments"][(6,1)]["valeurs"][1]), abs(bilans_els["moments"][(5,2)]["valeurs"][1]), abs(bilans_els["moments"][(4,3)]["valeurs"][1]))
    #             NEd_p = max((y for x in bilans_elu["effort_normaux"].values() for y in x), key=lambda x : abs(x[1]))[1]
    #             Nser_p = max((y for x in bilans_els["effort_normaux"].values() for y in x), key=lambda x : abs(x[1]))[1]
            
    #         ferraillage = calcul_ferraillage_dalot(
    #             Mser_t_a=Mser_t_a,
    #             MEd_t_tr=MEd_t_tr,
    #             Mser_t_tr=Mser_t_tr,
    #             MEd_r_a=MEd_r_a,
    #             Mser_r_a=Mser_r_a,
    #             MEd_r_tr=MEd_r_tr,
    #             Mser_r_tr=Mser_r_tr,
    #             MEd_p_a=MEd_p_a,
    #             Mser_p_a=Mser_p_a,
    #             MEd_p_tr=MEd_p_tr,
    #             Mser_p_tr=Mser_p_tr,
    #             NEd_p=NEd_p,
    #             Nser_p=Nser_p,
    #             MEd_t_a= MEd_t_a,
    #             et=et,
    #             er=er,
    #             ep=ep,
    #             h=h,
    #             classe_exposition=self.state.data["Matériau"].get("classe_exposition"),
    #             cnom=self.state.data["Matériau"].get("c_nom"),
    #             diametre_barre=self.state.data["Matériau"].get("diametre_barre"),
    #             classe_beton=self.state.data["Matériau"].get("classe_beton"),
    #             classe_acier=self.state.data["Matériau"].get("classe_acier"),
    #             classe_ciment=self.state.data["Matériau"].get("classe_ciment")
    #         )
    #         print(ferraillage)
            
    def calc_verifications(self):
        pass 
              
    def plot_graph(self,name):
        self.reset_right_action_check(name)
        self.reset_left_action_check(name)
        if "permanentes" in name and name != self.prev_graph_group:
            charges = self.state.data["Bilans"]["Charges permanentes"]["charges"]
            moments = self.state.data["Bilans"]["Charges permanentes"]["moments"]
            shear_forces = self.state.data["Bilans"]["Charges permanentes"]["efforts_tranchants"]
            reactions = self.state.data["Bilans"]["Charges permanentes"]["reactions"]
            normal_forces = self.state.data["Bilans"]["Charges permanentes"]["effort_normaux"]
            self.update_draw_canvas(charges, moments, shear_forces, reactions=None ,normal_forces=normal_forces)
        elif "UDL" in name and name != self.prev_graph_group:
            charges = self.state.data["Bilans"]["Charges UDL"]["charges"]
            moments = self.state.data["Bilans"]["Charges UDL"]["moments"]
            shear_forces = self.state.data["Bilans"]["Charges UDL"]["efforts_tranchants"]
            reactions = self.state.data["Bilans"]["Charges UDL"]["reactions"]
            normal_forces = self.state.data["Bilans"]["Charges UDL"]["effort_normaux"]
            self.update_draw_canvas(charges, moments, shear_forces, reactions=None ,normal_forces=normal_forces)
        if "TS" in name and name != self.prev_graph_group:
            charges = self.state.data["Bilans"]["Charges TS"]["charges"]
            moments = self.state.data["Bilans"]["Charges TS"]["moments"]
            shear_forces = self.state.data["Bilans"]["Charges TS"]["efforts_tranchants"]
            # reactions = self.state.data["Bilans"]["Charges TS"]["reactions"]
            normal_forces = self.state.data["Bilans"]["Charges TS"]["effort_normaux"]
            self.update_draw_canvas(charges, moments, shear_forces, reactions=None ,normal_forces=normal_forces)
        if "ELS" in name and name != self.prev_graph_group:
            charges = None
            moments = self.state.data["Bilans"]["Comb. ELS"]["moments"]
            shear_forces = self.state.data["Bilans"]["Comb. ELS"]["efforts_tranchants"]
            # reactions = self.state.data["Bilans"]["Comb. ELS"]["reactions"]
            normal_forces = self.state.data["Bilans"]["Comb. ELS"]["effort_normaux"]
            self.update_draw_canvas(charges, moments, shear_forces, reactions=None ,normal_forces=normal_forces)
        if "ELU" in name and name != self.prev_graph_group:
            charges = None
            moments = self.state.data["Bilans"]["Comb. ELU"]["moments"]
            shear_forces = self.state.data["Bilans"]["Comb. ELU"]["efforts_tranchants"]
            # reactions = self.state.data["Bilans"]["Comb. ELU"]["reactions"]
            normal_forces = self.state.data["Bilans"]["Comb. ELU"]["effort_normaux"]
            self.update_draw_canvas(charges, moments, shear_forces, reactions=None ,normal_forces=normal_forces)
        
        if "MF" in name:
            if "UDL" in name:
                self.canvas.set_mode("moments",1/20)
            else:
                self.canvas.set_mode("moments")
        elif "ET" in name :
            if "UDL" in name:
                self.canvas.set_mode("shear",1/45)
            else:
                self.canvas.set_mode("shear")
        elif "EN" in name:
            if "UDL" in name:
                self.canvas.set_mode("normal",1/45)
            else:
                self.canvas.set_mode("normal")
   
        elif "SM" in name:
            self.canvas.set_mode("mecanic") 
        self.prev_graph_group = name
   
    def update_canvas_(self):
        current_mode = self.canvas._mode
        self.canvas_worker = CanvasUpdateWorker(self.state)
        self.canvas_worker.signals.finished.connect(lambda data: self.on_canvas_ready(data, current_mode))
        self.canvas_worker.signals.error.connect(self.on_canvas_error)
      
        self.bottom_progress_bar.setVisible(True)
        self.container_left_toolbar.setEnabled(False)
        self.container_right_toolbar.setEnabled(False)
        self.label_bottom.setText("Mise à jour du dessin en cours ...")
        self.threadpool.start(self.canvas_worker.run)

    def on_canvas_ready(self, result, mode):
        self.bottom_progress_bar.setVisible(False)
        self.label_bottom.setText("Zone de dessin")
        self.container_left_toolbar.setEnabled(True)
        self.container_right_toolbar.setEnabled(True)

        if self.prev_graph_group:
            self.plot_graph(self.prev_graph_group)
        else:
            self.canvas.nb_ouvertures = self.state.data["Géométrie"].get("nombre_ouvertures")
            self.canvas.set_mode("structure")
        self.state.update("NeedRecalculation",False,"Bilans")
        # self.cal_bilans() 
        # self.calc_ferraillage()

    def on_canvas_error(self, message):
        self.bottom_progress_bar.setVisible(False)
        self.statusBar().clearMessage()
        print("Erreur lors du calcul :", message)
        # self.cal_bilans() 
        # self.calc_ferraillage()
             
# if __name__ == "__main__":
#     app = QApplication(sys.argv)
#     window = DalotProjectWindow(state=dalot_default_state)
#     window.show()
#     sys.exit(app.exec())