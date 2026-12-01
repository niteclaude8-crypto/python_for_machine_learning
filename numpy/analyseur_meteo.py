import numpy as np

villes = ["kinshasa", "paris", "new york", "tokyo", "sydney"]

np.random.seed(0)

temp = np.random.randint(-100, 100 , (len(villes) , 365))
pluies = np.random.randint(0, 100 , (len(villes) , 365))

################ Mask Boolean ##############

print("nombre de jour de gel par villes : " , temp[temp < 0].shape[0])

print("nombre de jour chauds et sans pluie par villes :" , temp[temp > 30][pluies[temp > 30] == 0].shape[0])