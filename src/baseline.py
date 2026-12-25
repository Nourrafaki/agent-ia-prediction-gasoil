# -*- coding: utf-8 -*-
"""
baseline.py - Reference naive : le prix dans 4 semaines = le prix d'aujourd'hui.
Meme decoupage chronologique 80/20 que train_models.py, pour une comparaison juste.
Usage (depuis la racine du projet) : python src/baseline.py
"""

import os

import numpy as np
import pandas as pd
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score

PROCESSED_PATH = os.path.join("data", "processed", "dataset_final.csv")
HORIZON = 4


def evaluer_baseline(chemin=PROCESSED_PATH, horizon=HORIZON, ratio=0.8):
    df = pd.read_csv(chemin, parse_dates=["date"]).sort_values("date")
    df["cible"] = df["prix"].shift(-horizon)
    df = df.dropna(subset=["cible"])
    test = df.iloc[int(len(df) * ratio):]
    return {
        "RMSE": float(np.sqrt(mean_squared_error(test["cible"], test["prix"]))),
        "MAE": float(mean_absolute_error(test["cible"], test["prix"])),
        "R2": float(r2_score(test["cible"], test["prix"])),
    }


if __name__ == "__main__":
    for nom, valeur in evaluer_baseline().items():
        print(nom + " = " + str(round(valeur, 4)))
