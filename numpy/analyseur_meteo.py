import numpy as np
import statistics as st
import random as rd


### Analyser Les Données Annuelles De 5 Villes

villes = ["kinshasa", "paris", "new york", "tokyo", "sydney"] # création de la liste contenant nos 5 villes

np.random.seed(10) # Ici nous centrons les données aléatoires à zéro

# création du tableau temp pour contenir les données aléatoires 
# On génère les données de -100deg à 100deg pour les 5 villes de la liste 'villes' et les 365 répresente le nombres de jours par an
temp = np.random.randint(-100, 100 , (len(villes) , 365)) 

# Création du tableau pluies pour contenir les données pluviales des villes
pluies = np.random.randint(0, 100 , (len(villes) , 365))

################ Mask Boolean ##############


print("nombre de jour de gel par villes : " , temp[temp < 0].shape[0]) 
print("nombre de jour chauds et sans pluie par villes :" , temp[temp > 30][pluies[temp > 30] == 0].shape[0])

temp[temp > 45] = st.mean([np.mean(temperature_moy.ravel()) for temperature_moy in temp]) # Affecter à la tempearature la moyenne respectives des villes lorsque la temperaturre > 45deg

print("Toutes les température superieur à 45deg sont remplacée par la moyenne de la ville ; le nouveau tableau numpy est :")
print(temp , "\n")

############### Slicing & Reshape ##########

# temp, pluies = temp[: , :-5].reshape(5,12,30) , pluies[: , :-5].reshape(5,12,30) # création de la 3D, passage de la 2D en 3D

# print("moyenne",[np.mean(temperature_moy.ravel()) for temperature_moy in temp]) !! Affichage de la moyenne mensuelle (Echec)

# print(temp,pluies)
# print(temp.shape,pluies.shape)

# print(temperature_moy for temperature_moy in temp) !! Affichage de la moyenne mensuelle (Echec), à approfondir !!

############### Broadcasting ################

# Broadcasting est la manière qui conciste à étendre la dimension d'un tableau

temp = temp - np.array([np.mean(temperature_moy.ravel()) for temperature_moy in temp]).reshape(len(villes), 1) # centrer le tableau temp : soustraire chaque ville par sa moyenne | etant donnée que la sequence contenant les moyennes est une liste , il faut donc la convertir en tableau de 1 dimension et reshape pour avoir un tuple de shape ( n , 1) 

print(temp , "\n")

# comme la fonction de normalisation z-score est une fonction lineaire , pas besoin de declarer une fonction avec def ; z sera le tableau numpy contenant le temp 
# pour calculer la normalisation savec z-score , on soustrait z par sa moyenne puis on divise le tout par l'ecartype de la population
f = lambda z : ( z - np.array([np.mean(temperature_moy.ravel()) for temperature_moy in temp]).reshape(len(villes), 1)) / np.array([st.pstdev(temperature_moy.ravel()) for temperature_moy in temp]).reshape(len(villes), 1)

print(f"fonction de standardisation pour temp {f(temp)}" , "\n")

############## Algèbre & Statistique #########

temp = np.corrcoef(temp) # temp devient un tableau de correlation

print("Temp devient un tableau de correlation pour voir quels sont les deux vector qui sont assez semblables ." , "\n")
print(temp , "\n")
print("Les  valeurs propre et vecteurs propres de tamp sont : ")
print(np.linalg.eig(temp) , "\n") # on montre les valeurs propres et vecteurs propres.
# pour que nous puissions avoir les deux villes qui se ressemble , il faut voir ( à mon avis ) les deux valeurs propres qui se ressemble plus par exemple : 0.92547 et 0.915786
# pour le faire je me suis dit de tout simplement regouper en couple les différentes indices des valeurs égaux en les convertissant en double

eigvalues,eigvector =  np.linalg.eig(temp)

print(eigvalues)

# villes_semblable = [tuple((indice , couple)) for indice , couple in enumerate(eigvalues) if type(couple) == float : double(couple)]

# for w  indice , value in enumerate(eigvalues):
#     value