import numpy as np
import cv2

print("A fabricar os óculos Thug Life...")

img = np.zeros((100, 300, 4), dtype=np.uint8)

cor_preta = (0, 0, 0, 255)
cor_branca = (255, 255, 255, 255)

cv2.rectangle(img, (20, 20), (130, 80), cor_preta, -1)
cv2.rectangle(img, (170, 20), (280, 80), cor_preta, -1)

cv2.rectangle(img, (130, 30), (170, 50), cor_preta, -1)

cv2.rectangle(img, (0, 20), (20, 40), cor_preta, -1)
cv2.rectangle(img, (280, 20), (300, 40), cor_preta, -1)

cv2.rectangle(img, (30, 30), (50, 40), cor_branca, -1)
cv2.rectangle(img, (40, 40), (60, 50), cor_branca, -1)
cv2.rectangle(img, (180, 30), (200, 40), cor_branca, -1)
cv2.rectangle(img, (190, 40), (210, 50), cor_branca, -1)

cv2.imwrite('filtro.png', img)

print("Sucesso! O ficheiro 'filtro.png' foi criado na sua pasta.")
print("Agora pode rodar o código do Desafio Master!")