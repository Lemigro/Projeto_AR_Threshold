# Visão Computacional: Explorando o Threshold

Este projeto foi desenvolvido como atividade prática para entender como os computadores "enxergam" e processam imagens digitais. A aplicação captura o vídeo da webcam em tempo real e aplica o conceito de **Threshold (Limiarização)**, transformando a imagem em preto e branco com base em um limite ajustável.

## Objetivo
Criar uma aplicação simples utilizando Python e OpenCV para visualizar na prática a conversão de uma imagem comum em uma imagem binária (preto e branco), permitindo a alteração do limite matemático em tempo real.

## Funcionalidades
* **Captura em tempo real:** Leitura da webcam ao vivo.
* **Escala de Cinza:** Conversão instantânea da imagem colorida para tons de cinza.
* **Threshold Ajustável:** Uma barra deslizante (*trackbar*) permite alterar o valor do limite (0 a 255) em tempo real.
* **Inversão de Cores:** Uma segunda barra permite inverter a lógica do Threshold (o que é preto vira branco e vice-versa).
* **Visualização Simultânea:** Exibição lado a lado da Imagem Original, Escala de Cinza e Threshold.

## Tecnologias Utilizadas
* **Python** * **OpenCV** (`opencv-python`)

## Como Executar o Projeto

1. **Pré-requisitos:** Certifique-se de ter o Python instalado em sua máquina.
2. **Instale o OpenCV:** Abra o terminal e execute o comando:
   ```bash
   pip install opencv-python
   ```
3. **Execute o arquivo:** No terminal, navegue até a pasta do projeto e rode:
   ```bash
   python threshold_cam.py
   ```
4. **Controles:**
   * Use as barras na janela `Threshold` para ajustar o limite e inverter a cor.
   * Pressione a tecla `q` para encerrar o programa.

## Conceitos Aprendidos
* **Pixel e Intensidade:** A imagem digital é formada por pixels. Na escala de cinza, a intensidade de cada pixel varia de 0 (preto absoluto) a 255 (branco absoluto).
* **O que é Threshold:** É uma operação matemática de comparação. Se o valor do pixel for maior que o limiar escolhido, ele se torna branco (255). Se for menor, torna-se preto (0).
* **Impacto da Iluminação:** Ambientes muito claros exigem limiares mais altos para separar objetos, enquanto ambientes escuros exigem limiares mais baixos.

---
**Desenvolvido por:** [Seu Nome] e [Nome da sua Dupla]