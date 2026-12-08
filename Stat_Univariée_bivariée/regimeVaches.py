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



