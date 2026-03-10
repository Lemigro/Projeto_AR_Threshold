import cv2

def nada(x):
    pass

print("Iniciando o programa... Aguarde!")
cap = cv2.VideoCapture(0, cv2.CAP_DSHOW)

cv2.namedWindow('Threshold')

cv2.createTrackbar('Limiar', 'Threshold', 127, 255, nada)

cv2.createTrackbar('Inverter (0=N, 1=S)', 'Threshold', 0, 1, nada)

print("Pressione a tecla 'q' para sair do programa.")

while True:
    ret, frame = cap.read()
    if not ret:
        print("Erro ao capturar imagem.")
        break

    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

    valor_limiar = cv2.getTrackbarPos('Limiar', 'Threshold')
    inverter = cv2.getTrackbarPos('Inverter (0=N, 1=S)', 'Threshold')

    if inverter == 1:
        tipo_thresh = cv2.THRESH_BINARY_INV
    else:
        tipo_thresh = cv2.THRESH_BINARY

    _, thresh = cv2.threshold(gray, valor_limiar, 255, tipo_thresh)

    cv2.imshow('Imagem Original', frame)
    cv2.imshow('Escala de Cinza', gray)
    cv2.imshow('Threshold', thresh)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()