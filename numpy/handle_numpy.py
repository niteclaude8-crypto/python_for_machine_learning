import numpy as np
import matplotlib.pyplot as plt

###################### basics of numpy

# tab_A = np.array([10, 20, 30, 40, 50])

# tab_B = np.ones((5, 5),dtype=int)

# tab_C = np.random.randn(5, 5)

# tab_D = np.linspace(0, 10, 10,dtype=int)

# tab_E = np.arange(0, 10, 2,dtype=float)

# tab_F = np.concatenate((tab_A, tab_D))

# tab_G = np.concatenate((tab_B, tab_C),axis=0)

# X = np.random.randn(5, 6)

# X = np.concatenate((X, np.ones((X.shape[0],1))) , axis=1)

# print(tab_A)
# print(tab_B)
# print(tab_C)
# print(tab_D)
# print(tab_E)
# print(tab_F)
# print(tab_G)
# print(X)
# print(X[tab_A < 0])

####################### image manipulation

# Image = np.random.randint(250, 260, (768, 1024), dtype=int)

# middle_of_image = Image[int(768 / 2), int(1024 / 2)]

# print(Image)
# plt.imshow(Image)
# plt.show()
# print(middle_of_image)

####################### standardisation

np.random.seed(0)
A = np.random.randint(0, 100, (10, 4))
D = (A - A.mean(axis=0)) / A.std(axis=0)

np.corrcoef(A)

print(D, "\n\n")
print(np.corrcoef(A.T))