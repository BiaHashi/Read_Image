# Importa o OpenCV, que permite trabalhar com imagens e vídeos.
import cv2

# Importa o NumPy, que permite trabalhar com arrays e matrizes.
# "np" é um apelido para escrever menos.
import numpy as np


# Lê o arquivo de imagem chamado butterfly.jpg.
# imread significa "Image Read" (ler imagem).
# A imagem é armazenada na variável imagem como um array do NumPy.
imagem = cv2.imread("butterfly.jpg")


# Cria uma cópia independente da imagem armazenada.
# copy() significa "copiar".
# A variável imagem passa a armazenar a cópia criada.
imagem = imagem.copy()


# Exibe a imagem em uma janela chamada "Teste".
# O primeiro parâmetro define o nome da janela.
# O segundo parâmetro indica a imagem que será exibida.
cv2.imshow("Teste", imagem)

# Aguarda indefinidamente até que uma tecla seja pressionada.
# O valor 0 indica que não existe um limite de tempo de espera.
cv2.waitKey(0)

# Fecha todas as janelas abertas pelo OpenCV.
cv2.destroyAllWindows()