import cv2
import numpy as np

imagem = cv2.imread("butterfly.jpg")

imagem = imagem.copy()

cv2.imshow("Teste", imagem)
cv2.waitKey(0)
cv2.destroyAllWindows()