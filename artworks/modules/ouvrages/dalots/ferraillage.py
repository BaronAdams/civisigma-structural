from pathlib import Path
import sys
current_dir = Path(__file__).parent
sys.path.append(str(current_dir.parent.parent))
from artworks.modules.physique.grandeurs import *
from artworks.modules.normes.eurocodes.EC2.flexion_composee import calcul_aciers_elu_section_rectangulaire_en_flexion_composee
from artworks.modules.normes.eurocodes.EC2.flexion import calcul_aciers_elu_section_rectangulaire

def calcul_ferraillage_dalot(MEd_t_a, Mser_t_a, MEd_t_tr, Mser_t_tr, MEd_r_a, Mser_r_a, MEd_r_tr, Mser_r_tr, MEd_p_a, Mser_p_a, MEd_p_tr, Mser_p_tr, NEd_p, Nser_p, et, er, ep, h, classe_exposition, cnom, diametre_barre, classe_beton, classe_acier, classe_ciment):
    H = h + et/2 + er/2
    ho_tablier = 2 * et/(2*et + 1.0)
    ho_radier = 2 * er/(2*er + 1.0)
    ho_piedroit = 2 * ep/(2*ep + 1.0)
    
    aciers_appuis_tablier = calcul_aciers_elu_section_rectangulaire(
        classe_exposition=classe_exposition,
        b= Length(1),
        h= Length(et),
        cnom= Length(cnom,'mm'),
        diametre_barre= Length(diametre_barre,'mm'),
        classe_beton= classe_beton,
        classe_acier= classe_acier,
        classe_ciment= classe_ciment,
        ho= Length(ho_tablier),
        t= 28,
        MEd= Moment(MEd_t_a),
        Mser= Moment(Mser_t_a),
        type_ouvrage= 'P',
        palier= 'H',
        μ_lu = None
    )
    
    aciers_travee_tablier = calcul_aciers_elu_section_rectangulaire(
        classe_exposition=classe_exposition,
        b= Length(1),
        h= Length(et),
        cnom= Length(cnom,'mm'),
        diametre_barre= Length(diametre_barre,'mm'),
        classe_beton= classe_beton,
        classe_acier= classe_acier,
        classe_ciment= classe_ciment,
        ho= Length(ho_tablier),
        t= 28,
        MEd= Moment(MEd_t_tr),
        Mser= Moment(Mser_t_tr),
        type_ouvrage= 'P',
        palier= 'H',
        μ_lu = None
    )
    ferraillage_tablier = {
        "A1tp":aciers_appuis_tablier['As1_u'],
        "A1rp":None,
        "A1ts":aciers_appuis_tablier['As2'],
        "A1rs":None,
        "A2tp":aciers_travee_tablier['As1_u'],
        "A2rp":None,
        "A2ts":aciers_travee_tablier['As2'],
        "A2rs":None,
        "A2t_min":aciers_travee_tablier['As_min'],
        "A1t_min":aciers_appuis_tablier['As_min'],
        "A2t_max":aciers_travee_tablier['As_max'],
        "A1t_max":aciers_appuis_tablier['As_max'],
    }
    
    aciers_appuis_radier = calcul_aciers_elu_section_rectangulaire(
        classe_exposition=classe_exposition,
        b= Length(1),
        h= Length(er),
        cnom= Length(cnom,'mm'),
        diametre_barre= Length(diametre_barre,'mm'),
        classe_beton= classe_beton,
        classe_acier= classe_acier,
        classe_ciment= classe_ciment,
        ho= Length(ho_radier),
        t= 28,
        MEd= Moment(MEd_r_a),
        Mser= Moment(Mser_r_a),
        type_ouvrage= 'P',
        palier= 'H',
        μ_lu = None
    )
    
    aciers_travee_radier = calcul_aciers_elu_section_rectangulaire(
        classe_exposition=classe_exposition,
        b= Length(1),
        h= Length(er),
        cnom= Length(cnom,'mm'),
        diametre_barre= Length(diametre_barre,'mm'),
        classe_beton= classe_beton,
        classe_acier= classe_acier,
        classe_ciment= classe_ciment,
        ho= Length(ho_radier),
        t= 28,
        MEd= Moment(MEd_r_tr),
        Mser= Moment(Mser_r_tr),
        type_ouvrage= 'P',
        palier= 'H',
        μ_lu = None
    )
    
    ferraillage_radier = {
        "A1tp":aciers_appuis_radier['As1_u'],
        "A1rp":None,
        "A1ts":aciers_appuis_radier['As2'],
        "A1rs":None,
        "A2tp":aciers_travee_radier['As1_u'],
        "A2rp":None,
        "A2ts":aciers_travee_radier['As2'],
        "A2rs":None,
        "A2t_min":aciers_travee_radier['As_min'],
        "A1t_min":aciers_appuis_radier['As_min'],
        "A2t_max":aciers_travee_radier['As_max'],
        "A1t_max":aciers_appuis_radier['As_max'],
    }
    
    aciers_appuis_piedroit = calcul_aciers_elu_section_rectangulaire(
        classe_exposition=classe_exposition,
        b= Length(1),
        h= Length(ep),
        cnom= Length(cnom,'mm'),
        diametre_barre= Length(diametre_barre,'mm'),
        classe_beton= classe_beton,
        classe_acier= classe_acier,
        classe_ciment= classe_ciment,
        ho= Length(ho_piedroit),
        t= 28,
        MEd= Moment(MEd_p_a),
        Mser= Moment(Mser_p_a),
        type_ouvrage= 'P',
        palier= 'H',
        μ_lu = None
    )
    
    aciers_travee_piedroit = calcul_aciers_elu_section_rectangulaire_en_flexion_composee(
        classe_exposition=classe_exposition,
        b= Length(1),
        h= Length(ep),
        lo= Length(H),
        cnom= Length(cnom,'mm'),
        diametre_barre= Length(diametre_barre,'mm'),
        classe_beton= classe_beton,
        classe_acier= classe_acier,
        classe_ciment= classe_ciment,
        ho= Length(ho_piedroit),
        t= 28,
        NEd= Force(NEd_p),
        Nser= Force(Nser_p),
        MEd= Moment(MEd_p_tr),
        Mser= Moment(Mser_p_tr),
        type_ouvrage= 'P',
        palier= 'H'
    )
    
    ferraillage_piedroit = {
        "A1tp":aciers_appuis_piedroit['As1_u'],
        "A1rp":None,
        "A1ts":aciers_appuis_piedroit['As2'],
        "A1rs":None,
        "A2tp":aciers_travee_piedroit['As1_u'],
        "A2rp":None,
        "A2ts":aciers_travee_piedroit['As2'],
        "A2rs":None,
        "A2t_min":aciers_travee_piedroit['As_min'],
        "A1t_min":aciers_appuis_piedroit['As_min'],
        "A2t_max":aciers_travee_piedroit['As_max'],
        "A1t_max":aciers_appuis_piedroit['As_max'],
    }
    
    return {
        "Tablier":ferraillage_tablier,
        "Radier": ferraillage_radier,
        "Piedroit": ferraillage_piedroit
    }