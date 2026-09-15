import cv2

# Lê a imagem
img = cv2.imread("butterfly.jpg")

# Exibe a imagem colorida
cv2.imshow("Imagem de Exibicao", img)

# Converte a imagem colorida p
gray_img = cv2.cvtColor(img,cv2.COLOR_RGB2GRAY)

cv2.imshow("Escala de Cinza", gray_img)

print(gray_img)

# Comando 
cv2.waitKey(0)