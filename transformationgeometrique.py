import cv2 
import matplotlib.pyplot as plt 
import numpy as np
import  os

# Tranformation geometrique d'une image
img = cv2.imread("images/img.png")
img = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
# Reduction de la taille d'une images
img = cv2.resize(img, None, fx=1, fy=1, interpolation = cv2.INTER_AREA)
result = cv2.cvtColor(img, cv2.COLOR_RGB2BGRA)

if cv2.imwrite("./resultat/resultat.png", result):
    print("l'images est bien enregistrer")
else:
    os.mkdir('./resultat')
    cv2.imwrite("./resultat/resultat.png", result)
    print("l'images est bien enregistrer dans le dossier creer")

# Rotation et translation
h, w = result.shape[:2]
M = cv2.getRotationMatrix2D((w/2, h/2), 30, 1)
M2 = np.float32([[1,0,40],[0,1,25]])
shifted = cv2.warpAffine(img, M2, (w, h))
rotated = cv2.warpAffine(shifted, M, (w, h))

# Transformtion affine a partir de 3 points

src = np.float32([
    [50, 50],
    [200, 50],
    [50, 200]
])

dst = np.float32([
    [10, 100],
    [200, 80],
    [80, 250]
])

M3 = cv2.getAffineTransform(src, dst)
warped = cv2.warpAffine(result, M3, (w, h))
plt.imshow(warped)
plt.show()