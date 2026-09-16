import cv2

# Lê a imagem butterfly.jpg
img = cv2.imread("butterfly.jpg")

# Exibe a imagem colorida
cv2.imshow("Imagem de Exibicao", img)

# Exibe o array 3D
print(img)
print()
# Converte a imagem colorida para escala de cinza
gray_img = cv2.cvtColor(img,cv2.COLOR_RGB2GRAY)

# Exibe a imagem em escala de cinza
cv2.imshow("Escala de Cinza", gray_img)

# Exibe o array 2D
print(gray_img)

# Limita o tempo de exibição (0 -> infinito / > 0 -> finito)
cv2.waitKey(0)