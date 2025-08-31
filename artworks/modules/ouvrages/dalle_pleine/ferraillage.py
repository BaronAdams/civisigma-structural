from artworks.modules.ouvrages.dalle_pleine.sollicitations import calcul_sollicitations_panneau_dalle
from pathlib import Path
import sys
current_dir = Path(__file__).parent
sys.path.append(str(current_dir.parent.parent.parent))
from artworks.modules.normes.eurocodes.EC2.flexion import calcul_aciers_elu_section_rectangulaire
from artworks.modules.physique.grandeurs import *
sys.path.append(str(current_dir.parent.parent.parent.parent))
from utils.types import *

def calcul_ferraillage_panneau_dalle(classe_exposition:str, cnom:Length, diametre_barre:Length, classe_beton:Concrete_Class, classe_acier: Steel_Class, classe_ciment:Cement_Class,palier: Literal["I","H"],lx, ly, g, q, e, A1x, A2x, A1y, A2y, type_panneau):
    sollicitations = calcul_sollicitations_panneau_dalle(lx, ly, g, q, e, A1x, A2x, A1y, A2y, type_panneau)
    b = Length(1)
    h = Length(e)
    Ac = b.to_m() * h.to_m()
    u = 2*h.to_m() + b.to_m()
    ho = Length(2 * Ac/u ,'m')
    if lx/ly < 0.4:
        MEd_x = Moment(sollicitations['Mtx_u'])
        Mser_x = Moment(sollicitations['Mtx_s'])
        aciers_x = calcul_aciers_elu_section_rectangulaire(classe_exposition, b, h, cnom, diametre_barre, classe_beton, classe_acier, classe_ciment, ho, 28, MEd_x, Mser_x, "B", palier)
        As1x = max(aciers_x['As1_u'], aciers_x['As_min'])
        As2x = aciers_x['As2']
        As1y = 0.2 * As1x
        As2y = 0.2 * As2x
    else:
        pass
    
    return {
        'sollicitations':sollicitations,
        'As1x':As1x, 
        'As2x':As2x,
        'As1y':As1y,
        'As2y':As2y
    }