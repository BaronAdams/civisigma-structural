import pandas as pd
import numpy as np

def parse_interval(i):
    parts = [p.strip() for p in i.split("-")]
    if len(parts) == 2 :
        try:
            min_val = float(parts[0]) if parts[0] else None
            max_val = float(parts[1]) if parts[1] else None
            return min_val, max_val
        except ValueError:
            pass
    return None,None

def custom_round_to_2_decimals(x):
    as_str = f"{x:.3f}"
    whole, decimals = as_str.split(".")
    third = int(decimals[2])
    
    if third >=5:
        return round(x + 0.001,2)
    else:
        return round(x,2)

def find_x_nearest_points(df, x_target):
    """Trouve les deux points x1 et x2 les plus proches de x_target dans le DataFrame."""
    df_sorted = df.sort_values(by="x")  # S'assurer que les données sont triées
    x_values = df_sorted["x"].values

    # Trouver l'index du plus proche voisin
    idx = np.searchsorted(x_values, x_target)

    # Sélectionner les points x1 et x2
    if idx == 0:
        x1, x2 = x_values[0], x_values[1]
    elif idx >= len(x_values):
        x1, x2 = x_values[-2], x_values[-1]
    else:
        x1, x2 = x_values[idx - 1], x_values[idx]

    # Récupérer les valeurs de f correspondantes
    y1 = df_sorted[df_sorted["x"] == x1]["y"].values[0]
    y2 = df_sorted[df_sorted["x"] == x2]["y"].values[0]

    return x1, x2, y1, y2

def find_y_nearest_points(df, y_target):
    """Trouve les deux points y1 et y2 les plus proches de y_target dans le DataFrame."""
    df_sorted = df.sort_values(by="y")  # S'assurer que les données sont triées
    y_values = df_sorted["y"].values

    # Trouver l'index du plus proche voisin
    idy = np.searchsorted(y_values, y_target)

    # Sélectionner les points y1 et y2
    if idy == 0:
        y1, y2 = y_values[0], y_values[1]
    elif idy >= len(y_values):
        y1, y2 = y_values[-2], y_values[-1]
    else:
        y1, y2 = y_values[idy - 1], y_values[idy]

    # Récupérer les valeurs de f correspondantes
    x1 = df_sorted[df_sorted["y"] == y1]["x"].values[0]
    x2 = df_sorted[df_sorted["y"] == y2]["x"].values[0]

    return x1, x2, y1, y2

def log_interpolate(x, X1, X2, Y1, Y2):
    """Interpole f(x) entre (X1, Y1) et (X2, Y2) en échelle logarithmique."""
    log_x = np.log(x)
    log_X1, log_X2 = np.log(X1), np.log(X2)
    
    return Y1 + ((log_x - log_X1) / (log_X2 - log_X1)) * (Y2 - Y1)

def interpolate_y(x,x1,y1,x2,y2):
    log_y1 = np.log(y1)
    log_y2 = np.log(y2)
    
    log_y = log_y1 + (log_y2 - log_y1)*(x-x1)/(x2-x1)
    return np.exp(log_y)
                