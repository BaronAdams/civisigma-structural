from PySide6.QtWidgets import QApplication, QMainWindow, QWidget, QToolButton, QVBoxLayout, QHBoxLayout, QPushButton, QSizePolicy, QFileDialog
from PySide6.QtGui import QAction, QIcon
from PySide6.QtCore import Qt, QSize, QTimer
import sys
import numpy as np
from pathlib import Path
from matplotlib.backends.backend_qt5agg import FigureCanvasQTAgg as FigureCanvas
from matplotlib.figure import Figure
from matplotlib.patches import Polygon
current_dir = Path(__file__).parent
sys.path.append(str(current_dir.parent))
from artworks.ui.dalle_pleine.views.geometrie import GeometrieDialog
from artworks.ui.dalle_pleine.views.chargement import ChargementDialog
from artworks.ui.dalle_pleine.views.materiaux import MateriauxDialog
# from views.bilans import BilansDialog
# from views.verifications import VerificationsDialog
# from views.ferraillage import FerraillageDialog
from artworks.ui.dalle_pleine.generated.project_window import Ui_MainWindow
sys.path.append(str(current_dir.parent.parent.parent))
from artworks.state.main import ProjetState, dalle_pleine_default_state


class InputDialogSequenceManager:
    def __init__(self, parent):
        self.parent = parent
        self.steps = ["Matériaux", "Géométrie","Chargement"]
        self.current_index = 0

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
        
class PlotGraphManager:
    def __init__(self, parent):
        self.parent = parent

    def plot(self, name):
        self.parent.reset_right_action_check(name)
        self.parent.reset_left_action_check(name)
        PlotFactory.plot_graph(name = name, canvas = self.parent.canvas)
        # print(step_name, " a été cliqué")

class PlotFactory:
    @staticmethod
    def plot_graph(name,canvas):
        if name == "ELU_MF":
            canvas.set_mode("moments")
        elif name == "ELS_MF":
            canvas.set_mode("moments")
        elif name == "ELU_ET":
            canvas.set_mode("shear")
        elif name == "ELS_ET":
            canvas.set_mode("shear")
        elif name == "ELU_EN":
            canvas.set_mode("deflection")
        elif name == "ELS_EN":
            canvas.set_mode("deflection")     
                 

class DialogFactory:
    @staticmethod
    def create_dialog(name, manager,state={"Matériaux": {},
                "Géométrie": {},
                "Chargement": {},
                "Bilans": {},
                "Vérifications": {},
                "Ferraillage": {}}, is_new_project = True):
        if name == "Géométrie":
            return GeometrieDialog(manager=manager, state=state, is_new_project = is_new_project)
            # return GeometrieDialog(manager=manager, state=state, is_new_project = is_new_project)
        elif name == "Matériaux":
            return MateriauxDialog(manager=manager, state=state, is_new_project = is_new_project)
        elif name == "Chargement":
            return ChargementDialog(manager=manager, state=state, is_new_project = is_new_project)
            # return ChargementDialog(manager=manager, state=state, is_new_project = is_new_project)
        elif name == "Bilans":
            return MateriauxDialog(manager=manager, state=state, is_new_project = is_new_project)
            # return BilansDialog(manager=manager, state=state, is_new_project = is_new_project)
        elif name == "Vérifications":
            return MateriauxDialog(manager=manager, state=state, is_new_project = is_new_project)
            # return VerificationsDialog(manager=manager, state=state, is_new_project = is_new_project)
        elif name == "Ferraillage":
            return MateriauxDialog(manager=manager, state=state, is_new_project = is_new_project)
            # return FerraillageDialog(manager=manager, state=state, is_new_project = is_new_project)

        # return GenericDialog(name, manager)

class DallePleineCanvas(FigureCanvas):
    def __init__(self, parent=None, Lx=3.6, Ly=7):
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
        self._mode = "structure"
        self.bar_color = "black"
        self.current_xlim = None
        self.current_ylim = None

        self._pan_active = False
        self._last_mouse_pos = None
        self._history = []
        self._redo_stack = []
        self._save_view()
        
        self.Lx = Lx
        self.Ly = Ly

        self.plot_slab()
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
        
        drawing_width = self.Lx
        drawing_height = self.Ly
        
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
        self.plot_slab(is_changing_theme = True)

    def set_mode(self, mode):
        self._mode = mode
        self.plot_slab()

    def zoom(self, event):
        base_scale = 1.2
        xdata, ydata = event.xdata, event.ydata
        if xdata is None or ydata is None:
            return
        scale = 1 / base_scale if event.button == 'up' else base_scale
        xlim = self.ax.get_xlim()
        ylim = self.ax.get_ylim()
        dx0 = xdata - xlim[0]
        dx1 = xlim[1] - xdata
        dy0 = ydata - ylim[0]
        dy1 = ylim[1] - ydata
        
        new_xlim = [xdata - dx0 * scale, xdata + dx1 * scale]
        new_ylim = [ydata - dy0 * scale, ydata + dy1 * scale]
        self.current_xlim = new_xlim
        self.current_ylim = new_ylim
        self.ax.set_xlim(new_xlim)
        self.ax.set_ylim(new_ylim)
        self.draw()
    
    def zoom_out_70(self,is_changing_theme=None):
        zoom_out_factor = 0.7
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

    def plot_slab(self,is_changing_theme = None):
        self.ax.clear()
        self.ax.set_aspect('equal')
        nodes = {
            1: (0, self.Ly), 2: (self.Lx, self.Ly), 3: (self.Lx, 0),
            4: (0, 0)
        }

        for i, j in [(1,2),(2,3),(3,4),(4,1)]:
            self.ax.plot([nodes[i][0], nodes[j][0]], [nodes[i][1], nodes[j][1]], color=self.bar_color, linewidth=2)

        for i in nodes:
            self.draw_support(nodes[i])

        if self._mode == "moments":
            data = {
                (1, 2): {"type": "poly", "valeurs":(-145.09,97.72,-179.89)},
                (3, 2): {"type": "poly", "valeurs":(-129.89,67.72, -145.09)},
                (4, 3): {"type": "poly", "valeurs":(-145.09,97.72,-179.89)},
                (4,1): {"type": "poly", "valeurs":(-129.89,67.72, -145.09)}
            }
            self.plot_moments(data,nodes)
            self.zoom_out_70(is_changing_theme)
        elif self._mode == "shear":
            data = {
                (1, 2): [(0, 280.9), (self.Lx/2, 280.9), (self.Lx/2, -280.9), (self.Lx, -280.9)],
                (3, 2): [(0, 301),(self.Ly/2,0), (self.Ly, 308.6)],
                (4, 3): [(0, 280.9), (self.Lx/2, 280.9), (self.Lx/2, -280.9), (self.Lx, -280.9)],
                (4, 1): [(0, 301),(self.Ly/2,0), (self.Ly, 308.6)],
            
            }
            self.plot_shear(data,nodes)
            self.zoom_out_70(is_changing_theme)
        elif self._mode == "deflection":
            self.plot_parabolic(nodes, kind="deflection")
            self.zoom_out_70(is_changing_theme)

        self.apply_theme(is_changing_theme)

    def draw_support(self, pos):
        x, y = pos
        tri = Polygon([[x-0.1, y-0.2], [x+0.1, y-0.2], [x, y-0.01]],
                      closed=True,
                      edgecolor='white' if self._theme == 'dark' else 'black',
                      facecolor='gray' if self._theme == 'dark' else 'black')
        self.ax.add_patch(tri)

    def plot_moments(self,data, nodes):
        for (i, j), info in data.items():
            type_courbe = info["type"]
            valeurs = info["valeurs"]

            if len(valeurs) != 3:
                continue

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

            x_vals = np.array([0, L_loc/2, L_loc])
            y_vals = np.array(valeurs)

            if type_courbe == 'poly':
                coeffs = np.polyfit(x_vals, y_vals, 2)
                f = np.poly1d(coeffs)
                x_dense = np.linspace(0, L_loc, 200)
                y_dense = f(x_dense)
            else:
                x_dense = np.linspace(0, L_loc, 3)
                y_dense = np.interp(x_dense, x_vals, y_vals)

            base_pts = [start + x * t for x in x_dense]
            courbe_pts = [bp + y * n/300 for bp, y in zip(base_pts, y_dense)]
            poly = base_pts + courbe_pts[::-1]
            self.ax.fill([p[0] for p in poly], [p[1] for p in poly], hatch='//', color=color, alpha=0.5)
            self.ax.plot([p[0] for p in courbe_pts], [p[1] for p in courbe_pts], color=color, lw=1.5)

            for x0, y0 in zip(x_vals, y_vals):
                pt = start + x0 * t + y0 * n/300
                self.ax.text(pt[0]+0.05, pt[1]+0.05, f"{y0:.1f}", fontsize=7, color=color)
            self.apply_settings_view()

    
    def plot_shear(self, data, nodes):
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

            x_dense = np.linspace(s_vals[0],s_vals[-1],15)
            v_dense = np.interp(x_dense, s_vals, v_vals)
            
            base_pts = [start + s*t for s in x_dense]
            courbe_pts = [bp + v*n/500 for bp, v in zip(base_pts, v_dense)]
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
                pt = start + s*t + v*n/500
                self.ax.text(pt[0]+0.05, pt[1]+0.05, f"{v:.2f}", fontsize=7, color=color)
        self.apply_settings_view()
            
    def plot_reactions(self, data, nodes):
        for (i,j),(r1,r2) in data.items():
            for k, val in zip((i,j),(r1,r2)):
                x,y = nodes[k]
                direction = 1 if val > 0 else -1
                self.ax.arrow(x, y, 0, 0.4*direction, head_width=0.1, head_length=0.15, fc='red',ec='red')
                self.ax.text(x + 0.1, y + 0.45 * direction, f"R{k} = {val:.2f}", color='red', fontsize=8)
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

        for i, j in [(1, 2), (2, 3), (3, 4), (4, 1)]:
            vertical = nodes[i][0] == nodes[j][0]
            parabolic(self.ax, nodes[i], nodes[j], vertical)
        self.apply_settings_view()

class DallePleineProjectWindow(QMainWindow):
    def __init__(self,state: ProjetState,is_new_project=False):
        super().__init__()
        self.ui = Ui_MainWindow()
        self.ui.setupUi(self)
        self.rightToolBarActions = {}
        self.leftToolBarActions = {}
        self.state = state
        self.is_new_project = is_new_project
        self.input_dialog_manager = InputDialogSequenceManager(self)
        self.plot_graph_manager = PlotGraphManager(self)
        self.task_manager = TaskManager(self)
        
        self.canvas = DallePleineCanvas(self)

        self.ui.layoutDessin.setContentsMargins(0,0,0,0)
        self.ui.layoutDessin.setSpacing(0)

        self.ui.layoutDessin.addWidget(self.canvas)
        self.ui.centralwidget.setLayout(self.ui.layoutDessin)
        self.setCentralWidget(self.ui.centralwidget)
        
        container_right_toolbar = QWidget()
        container_right_toolbar.setMinimumWidth(self.ui.toolBar_3.sizeHint().width())
        layout_right_toolbar = QVBoxLayout(container_right_toolbar)
        layout_right_toolbar.setAlignment(Qt.AlignmentFlag.AlignLeft)
        layout_right_toolbar.setContentsMargins(5,0,5,0)
        layout_right_toolbar.setSpacing(5)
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
            layout_right_toolbar.addWidget(btn)
            action.triggered.connect(lambda _, n = action.text(): self.input_dialog_manager.open_dialog(n))
            self.ui.toolBar_3.removeAction(action)
            self.rightToolBarActions[action.text()] = action
            
        self.ui.toolBar_3.addWidget(container_right_toolbar)
        
        container_left_toolbar = QWidget()
        container_left_toolbar.setMinimumWidth(self.ui.toolBar_2.sizeHint().width())
        layout_left_toolbar = QVBoxLayout(container_left_toolbar)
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
            btn.setMinimumWidth(180)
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
            elif "ELU" in action.text() or "ELS" in action.text():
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
                action.triggered.connect(lambda _, n = action.text(): self.plot_graph_manager.plot(n))
            layout_left_toolbar.addWidget(btn)
            self.ui.toolBar_2.removeAction(action)
            self.leftToolBarActions[action.text()] = action
            
        self.ui.toolBar_2.addWidget(container_left_toolbar)
        
        for action in self.ui.toolBar.actions():
            action.triggered.connect(lambda _, n = action.text(): self.task_manager.do_task(n))
         
        self.show()
        if self.is_new_project:
            self.input_dialog_manager.start()
        self.is_new_project = False
            
    def reset_right_action_check(self, current):
        for name, action in self.rightToolBarActions.items():
            action.setChecked(name == current)
    
    def reset_left_action_check(self, current):
        for name, action in self.leftToolBarActions.items():
            action.setChecked(name == current)


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = DallePleineProjectWindow(state=dalle_pleine_default_state)
    window.show()
    sys.exit(app.exec())