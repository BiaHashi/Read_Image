# Importa o OpenCV, que permite trabalhar com imagens e vídeos.
import cv2


# Lê o arquivo de imagem chamado butterfly.jpg.
# imread significa "Image Read" (ler imagem).
# A imagem é armazenada na variável img como um array do NumPy.
img = cv2.imread("butterfly.jpg")


# Exibe a imagem colorida em uma janela.
# imshow significa "Image Show" (mostrar imagem).
# O primeiro parâmetro define o nome da janela.
# O segundo parâmetro indica a imagem que será exibida.
cv2.imshow("Imagem de Exibicao", img)


# Mostra no terminal o array tridimensional (3D) da imagem.
# As três dimensões representam altura, largura e canais de cor.
# O OpenCV utiliza, por padrão, os canais BGR (azul, verde e vermelho).
print(img)

# Insere uma linha em branco no terminal.
print()


# Converte a imagem colorida para escala de cinza.
# cvtColor significa "Convert Color" (converter cor).
# img = imagem original que será convertida.
# COLOR_RGB2GRAY = código de conversão de RGB para escala de cinza.
# A imagem convertida é armazenada na variável gray_img.
gray_img = cv2.cvtColor(img,cv2.COLOR_RGB2GRAY)


# Exibe a imagem em escala de cinza em uma nova janela.
cv2.imshow("Escala de Cinza", gray_img)


# Mostra no terminal o array bidimensional (2D) da imagem.
# As duas dimensões representam altura e largura.
# Cada pixel possui apenas um valor de intensidade de cinza,
# variando de 0 (preto) até 255 (branco).
print(gray_img)


# Aguarda que alguma tecla seja pressionada.
# O parâmetro representa o tempo de espera em milissegundos.
# 0 = aguarda indefinidamente até uma tecla ser pressionada.
# Valores maiores que 0 = determinam um tempo máximo de espera.
cv2.waitKey(0)