import cv2

print("Iniciando o detector de rostos... Aguarde!")

caminho_cascade = cv2.data.haarcascades + 'haarcascade_frontalface_default.xml'
face_cascade = cv2.CascadeClassifier(caminho_cascade)

if face_cascade.empty():
    print("ERRO: Não foi possível carregar o arquivo XML do classificador.")
    print("Verifique se o OpenCV foi instalado corretamente (pip install opencv-python).")
    exit()

cap = cv2.VideoCapture(0, cv2.CAP_DSHOW)

print("Pressione a tecla 'q' para sair do programa.")

while True:
    ret, frame = cap.read()
    if not ret:
        print("Erro ao capturar imagem da webcam.")
        break

    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

    faces = face_cascade.detectMultiScale(gray, scaleFactor=1.3, minNeighbors=5)

    rosto_encontrado = False

    for (x, y, w, h) in faces:
        cv2.rectangle(frame, (x, y), (x+w, y+h), (255, 0, 0), 2)
        rosto_encontrado = True

    if rosto_encontrado:
        cv2.putText(frame, "Rosto Detectado!", (20, 50), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)
    else:
        cv2.putText(frame, "Procurando rosto...", (20, 50), cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0, 0, 255), 1)

    cv2.imshow('Meu Primeiro Filtro de Rosto (Face Tracking)', frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()