import cv2 
import matplotlib.pyplot as plt 
import numpy as np
import  os

# Tranformation geometrique d'une image
img = cv2.imread("images/img.png")
img = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
# Reduction de la taille d'une images
img = cv2.resize(img, None, fx=0.5, fy=0.5, interpolation = cv2.INTER_AREA)
result = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
plt.imshow(img)
if cv2.imwrite("./resultat/resultat.png", result):
    print("l'images est bien enregistrer")
else:
    os.mkdir('./resultat')
    cv2.imwrite("./resultat/resultat.png", result)
    print("l'images est bien enregistrer dans le dossier creer")
