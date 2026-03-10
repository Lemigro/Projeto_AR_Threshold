import cv2
import numpy as np

print("A iniciar o Desafio Master... Aguarde!")

# 1. Carregar o classificador de rostos
caminho_cascade = cv2.data.haarcascades + 'haarcascade_frontalface_default.xml'
face_cascade = cv2.CascadeClassifier(caminho_cascade)

# 2. Carregar a imagem do filtro (ex: óculos ou chapéu)
# O cv2.IMREAD_UNCHANGED é obrigatório para carregar a transparência (Canal Alpha)
filtro_img = cv2.imread('filtro.png', cv2.IMREAD_UNCHANGED)

if filtro_img is None:
    print("ERRO: Não encontrei o ficheiro 'filtro.png'.")
    print("Certifique-se de que a imagem está na mesma pasta do código!")
    exit()

cap = cv2.VideoCapture(0, cv2.CAP_DSHOW)

print("Pressione a tecla 'q' para sair do programa.")

while True:
    ret, frame = cap.read()
    if not ret:
        break

    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    faces = face_cascade.detectMultiScale(gray, scaleFactor=1.3, minNeighbors=5)

    for (x, y, w, h) in faces:
        # Em vez de desenhar um retângulo, vamos colocar a nossa imagem!
        
        # 1. Definir a largura do filtro igual à largura do rosto detectado
        largura_filtro = w
        
        # 2. Calcular a altura proporcional para não distorcer a imagem
        proporcao = filtro_img.shape[0] / filtro_img.shape[1]
        altura_filtro = int(largura_filtro * proporcao)
        
        # 3. Redimensionar o filtro para o tamanho exato do rosto naquele momento
        filtro_redimensionado = cv2.resize(filtro_img, (largura_filtro, altura_filtro))
        
        # 4. Definir onde o filtro vai ficar (Ex: para óculos, fica a um terço da altura do rosto)
        # Se for um chapéu, podem mudar para: y_offset = y - altura_filtro
        y_offset = y + int(h / 3) 
        x_offset = x
        
        # 5. Lógica de sobreposição (Misturar a transparência do PNG com o vídeo)
        for i in range(altura_filtro):
            for j in range(largura_filtro):
                # Verificar se o filtro não está a sair fora dos limites do ecrã
                if y_offset + i < frame.shape[0] and x_offset + j < frame.shape[1]:
                    # Ler o valor Alpha (transparência) do pixel
                    alpha = filtro_redimensionado[i, j, 3] / 255.0
                    
                    # Se o pixel não for totalmente transparente, desenha-o por cima do vídeo
                    if alpha > 0:
                        frame[y_offset + i, x_offset + j] = (
                            alpha * filtro_redimensionado[i, j, 0:3] + 
                            (1 - alpha) * frame[y_offset + i, x_offset + j]
                        )

    cv2.imshow('Desafio Master: Filtro Interativo', frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()