from PIL import Image ,ImageEnhance,ImageFilter,ImageOps
import matplotlib.pyplot as plt
import os 


fichier = "image.png"
image_originale = Image.open(fichier)

plt.figure()
plt.subplot(1,2,1)
plt.imshow(image_originale)
plt.axis("off")

image_originale.save("results/image_originale.png")

image_redimensionnée = image_originale.resize((300,150))

plt.subplot(1,2,2)
plt.imshow(image_redimensionnée)
plt.axis("off")

image_redimensionnée.save("results/image_redimensionnée.png")

# Objectif : Nous redimensionnons l'image pour réduire le nombre de pixels 
# et faciliter le traitement.
# Effet observé : On remarque, après comparaison, 
# que la taille de l'image a diminué par rapport à l'image originale.

luminosité = ImageEnhance.Brightness(image_originale)
image_luminosite_augmente = luminosité.enhance(1.5)


plt.figure()
plt.subplot(1,2,1)
plt.imshow(image_originale)
plt.axis("off")

plt.subplot(1,2,2)
plt.imshow(image_luminosite_augmente)
plt.axis("off")

image_luminosite_augmente.save("results/image_luminosite_augmente.png")


# Objectif : Nous avons augmenté la luminosité pour améliorer la visibilité des détails de l'image.
# Effet observé : On observe que l'image est plus claire que l'image originale,
#  avec les zones sombres mieux visibles.



image_gris = image_originale.convert("L")


plt.figure()
plt.subplot(1,2,1)
plt.imshow(image_originale)
plt.axis("off")

plt.subplot(1,2,2)
plt.imshow(image_gris)
plt.axis("off")

image_gris.save("results/image_gris.png")

#objectif :Réduire une image couleur en une seule couche d’intensité
#effet observé : Après conversion en niveaux de gris, l’image perd sa couleur originale 
# et ne conserve que les intensités lumineuses



seuil = 128
sortie_max = 255
sortie_min = 0

def seuil_func(p):
    if p > seuil:
        return sortie_max
    else:
        return sortie_min

img_seuil = image_gris.point(seuil_func)

plt.figure()
plt.subplot(1,2,1)
plt.imshow(image_gris)
plt.axis("off")

plt.subplot(1,2,2)
plt.imshow(img_seuil)
plt.axis("off")


img_seuil.save("results/image_binarisee.png")

#objectif: mettre l'image en 2 couleurs 1 pour le fond et l'autre pour les lignes pour faciliter 
#observation des données
#effet observé : on observe que l'image binarisée contient juste 2 couleurs jaune pour le fonds 
#et noirs pour les lignes par rapport de l'image gris

image_contours = image_originale.filter(ImageFilter.CONTOUR)


plt.figure()
plt.subplot(1,2,1)
plt.imshow(image_gris)
plt.axis("off")


plt.subplot(1,2,2)
plt.imshow(image_contours)
plt.axis("off")

image_contours.save("results/image_contours.png")

# Objectif : Appliquer un filtre de détection de contours permet de mettre en évidence les limites et les détails structuraux de l'image
# Effet observé : On observe que seuls les contours et les formes importantes de l'image sont visibles.


test_1 = image_originale.filter(ImageFilter.GaussianBlur(1))
test_2 = image_originale.filter(ImageFilter.GaussianBlur(2))
test_3 = image_originale.filter(ImageFilter.GaussianBlur(3))

plt.figure(figsize=(12,4))
plt.subplot(1,3,1)
plt.imshow(test_1)
plt.axis("off")

plt.subplot(1,3,2)
plt.imshow(test_2)
plt.axis("off")

plt.subplot(1,3,3)
plt.imshow(test_3)
plt.axis("off")

test_1.save("results/image_flou_gaussien.png")

#objectif: Appliquer le filtrage pour suppression le filtrage
#effet observé : on observe plus on augmente le rayon l'image peut plus claire et plus visible


image_egalisee = ImageOps.equalize(image_gris)

plt.figure()
plt.subplot(1,2,1)
plt.imshow(image_gris)
plt.axis("off")

plt.subplot(1,2,2)
plt.imshow(image_egalisee)
plt.axis("off")

image_egalisee.save("results/image_egalisee.png")

#objectif : Comparaison pour verifier si on prendre le bon resultat
#effet observé : on observe que l'image egalisée montre des détails qu'on vue pas dans l'image gris


histo = image_gris.histogram()
plt.figure()
plt.plot(histo)


plt.tight_layout()
plt.show()