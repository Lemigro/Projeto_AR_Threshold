# Visão Computacional: Do Threshold ao Face Tracking

Este repositório contém as atividades práticas desenvolvidas para a disciplina de Visão Computacional. O objetivo do projeto é entender, na prática, como os computadores "enxergam", processam imagens digitais e identificam padrões humanos utilizando Python e a biblioteca OpenCV.

O projeto está dividido em duas etapas principais:

---

## Etapa 1: Explorando o Threshold (Limiarização)
Nesta etapa, focamos na manipulação de pixels individuais e suas intensidades de cor. A aplicação captura o vídeo da webcam e converte a imagem comum em uma imagem binária (preto e branco) com base em um limite matemático.

### Funcionalidades
* **Escala de Cinza:** Conversão em tempo real da imagem colorida.
* **Threshold Ajustável:** Uma barra deslizante (*trackbar*) permite alterar o valor do limite (0 a 255) ao vivo.
* **Inversão de Cores:** Uma segunda barra inverte a lógica do Threshold (o que é preto vira branco e vice-versa).
* **Visualização Simultânea:** Exibição lado a lado da Imagem Original, Escala de Cinza e Threshold.

### Conceitos Aprendidos
* **Pixel e Intensidade:** Na escala de cinza, o valor vai de 0 (preto) a 255 (branco).
* **Threshold:** Operação matemática de comparação. Pixels acima do limiar ficam brancos; abaixo, ficam pretos.
* **Impacto da Iluminação:** Ambientes muito claros exigem limiares mais altos, enquanto ambientes escuros exigem limiares baixos.

---

## Etapa 2: Face Tracking e Filtro Dinâmico (Desafio Master)
Aqui, evoluímos da análise de pixels para a detecção de padrões estruturais usando Inteligência Artificial (Classificadores em Cascata). O programa identifica rostos em tempo real e aplica um "filtro" dinâmico (óculos "Thug Life") que acompanha o movimento e redimensiona conforme a distância.

### Funcionalidades
* **Detecção em Tempo Real:** Localização de faces utilizando o `haarcascade_frontalface_default.xml`.
* **Rastreamento Multi-Face:** Capacidade de detectar e rastrear múltiplas pessoas simultaneamente.
* **Desafio Master (Filtro com Canal Alpha):** Sobreposição de uma imagem PNG (óculos) com fundo transparente, calculando a matemática da transparência para fundir o filtro com o vídeo perfeitamente.
* **Redimensionamento Dinâmico:** O filtro aumenta ou diminui proporcionalmente à distância do rosto da câmera.

### Conceitos Aprendidos
* **Haar Cascades:** Arquivos pré-treinados que ensinam o computador a buscar padrões de contraste (como a sombra dos olhos e a linha do nariz) para identificar um rosto.
* **Detecção vs. Reconhecimento:** O programa sabe *onde* está um rosto (coordenadas X e Y), mas não sabe *de quem* é.
* **Limitações do Algoritmo:** O rastreamento falha se o rosto for coberto (mão, máscara) ou virado de perfil, pois o padrão geométrico de contraste é quebrado.
* **Canal Alpha:** A quarta dimensão de um pixel (RGBA), que controla a transparência de imagens sobrepostas.

---

## Tecnologias Utilizadas
* **Python** * **OpenCV** (`opencv-python`)
* **NumPy** (Para manipulação de matrizes de imagem)

---

## Como Executar o Projeto

1. **Pré-requisitos:** Certifique-se de ter o Python instalado.
2. **Instale as dependências:**
   ```bash
   pip install opencv-python numpy
   ```
3. **Para rodar a Etapa 1 (Threshold):**
   ```bash
   python threshold_cam.py
   ```
4. **Para rodar a Etapa 2 (Face Tracking / Filtro):**
   * Primeiro, gere o asset (óculos) rodando:
     ```bash
     python criar_asset.py
     ```
   * Em seguida, rode a aplicação principal:
     ```bash
     python desafio_master.py
     ```
   *(Pressione a tecla `q` em qualquer janela de vídeo para encerrar as aplicações).*

---
**Desenvolvido por:** Pedro H. A. Nascimento