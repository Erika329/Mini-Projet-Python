'''
Objectif: Modification du régime alimentaire des vaches dans le but 
d'augmeter la production laitière.
Données :   - 15 vaches nourries pendant 1 mois avec l'aliment habituel X 
            - Production quotidienne moyenne du lait (Kg)
            - Les mêmes vaches nourries avec le nouveau aliment Y 
            - Production quotidienne moyenne du lait (Kg) avec l'aliment Y
'''
import pandas as pd 
import numpy as np
import matplotlib.pyplot as plt
from scipy.stats import linregress

data = pd.read_csv(
                    "data/fiabilite.csv",
                    sep=";",
                    decimal=",",
                    engine="python",
                    encoding="latin1")
print(data)

X = data.iloc[:,1]
Y = data.iloc[:,2]

# Analyse univariée 
#Minimum et maximum de la production en Kg/J avec les aliments X et Y
minimum_X = np.min(X)
maximum_X = np.max(X)
minimum_Y = np.min(Y)
maximum_Y = np.max(Y)
print(f"Minimum de X: {minimum_X} Kg/J", f"Maximum de X: {maximum_X} Kg/J")
print(f"Minimum de Y: {minimum_Y} Kg/J", f"Maximum de Y: {maximum_Y} Kg/J")

#etendue
np.ptp(X)
np.ptp(Y)

# mediane
mediane_X = np.quantile(X, 0.5)
mediane_Y = np.quantile(Y, 0.5)

# quartiles
# premier quartile Q1 et troisieme quartile Q3
Q1_X = np.quantile(X, 0.25)
Q3_X = np.quantile(X, 0.75)
Q1_Y = np.quantile(Y, 0.25)
Q3_Y = np.quantile(Y, 0.75)

print(f"Q1 de X: {Q1_X} Kg/J", f"Q3 de X: {Q3_X} Kg/J")
print(f"Q1 de Y: {Q1_Y} Kg/J", f"Q3 de Y: {Q3_Y} Kg/J")

# ecart interquartile
IQR_X = Q3_X - Q1_X
IQR_Y = Q3_Y - Q1_Y
print(f"Ecart interquartile de X: {IQR_X} Kg/J", f"Ecart interquartile de Y: {IQR_Y} Kg/J")