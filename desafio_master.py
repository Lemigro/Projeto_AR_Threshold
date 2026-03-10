import cv2
import numpy as np

print("Iniciando o Desafio Expert (Oculos e Coroa)...")

caminho_cascade = cv2.data.haarcascades + 'haarcascade_frontalface_default.xml'
face_cascade = cv2.CascadeClassifier(caminho_cascade)

# Carrega os nossos dois assets perfeitos
oculos_img = cv2.imread('assets/filtro.png', cv2.IMREAD_UNCHANGED)
coroa_img = cv2.imread('assets/coroa.png', cv2.IMREAD_UNCHANGED)

if oculos_img is None or coroa_img is None:
    print("ERRO: Nao encontrei as imagens. Rode o criar_asset.py e o criar_coroa.py primeiro!")
    exit()

cap = cv2.VideoCapture(0, cv2.CAP_DSHOW)
filtro_atual = 1

print("CONTROLES: '1' para Oculos | '2' para Coroa | 'q' para Sair")

while True:
    ret, frame = cap.read()
    if not ret: break

    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    faces = face_cascade.detectMultiScale(gray, scaleFactor=1.3, minNeighbors=5)

    for (x, y, w, h) in faces:
        if filtro_atual == 1:
            # Lógica dos Óculos (Meio do rosto)
            img_usada = oculos_img
            largura_filtro = w
            altura_filtro = int(largura_filtro * (img_usada.shape[0] / img_usada.shape[1]))
            x_offset = x
            y_offset = y + int(h / 3) 
            
        elif filtro_atual == 2:
            # Lógica da Coroa (Em cima da cabeça)
            img_usada = coroa_img
            largura_filtro = int(w * 1.1) # Coroa um pouquinho mais larga que o rosto
            altura_filtro = int(largura_filtro * (img_usada.shape[0] / img_usada.shape[1]))
            
            x_offset = x - int(w * 0.05)
            # A mágica aqui: o Y (altura) menos a altura do filtro joga ela para cima da cabeça!
            y_offset = y - int(altura_filtro * 0.8) 

        filtro_redimensionado = cv2.resize(img_usada, (largura_filtro, altura_filtro))
        
        for i in range(altura_filtro):
            for j in range(largura_filtro):
                # O max(0, ...) garante que o programa não trave se a coroa sair pelo topo da tela
                pos_y = y_offset + i
                pos_x = x_offset + j
                
                if 0 <= pos_y < frame.shape[0] and 0 <= pos_x < frame.shape[1]:
                    alpha = filtro_redimensionado[i, j, 3] / 255.0
                    if alpha > 0:
                        frame[pos_y, pos_x] = (
                            alpha * filtro_redimensionado[i, j, 0:3] + 
                            (1 - alpha) * frame[pos_y, pos_x]
                        )

    nome_filtro = "Oculos" if filtro_atual == 1 else "Coroa"
    cv2.putText(frame, f"Filtro: {nome_filtro} (Teclas 1 e 2)", (10, 30), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 0), 2)

    cv2.imshow('Desafio Expert: Oculos e Coroa', frame)

    tecla = cv2.waitKey(1) & 0xFF
    if tecla == ord('q'): break
    elif tecla == ord('1'): filtro_atual = 1
    elif tecla == ord('2'): filtro_atual = 2

cap.release()
cv2.destroyAllWindows()