# Air Draw

Air Draw é um projeto de visão computacional que permite desenhar no ar utilizando apenas a mão e uma webcam.

O sistema detecta a posição dos dedos em tempo real e transforma o movimento do dedo indicador em um pincel digital na tela.

## Tecnologias utilizadas

- Python
- OpenCV
- MediaPipe

Essas bibliotecas são responsáveis pela captura de vídeo, detecção das mãos e interpretação dos gestos utilizados para controlar o desenho.

## Como funciona

O projeto utiliza o rastreamento de mãos do MediaPipe para identificar 21 pontos da mão.

A partir desses pontos é possível identificar gestos específicos e associá-los a ações dentro do programa.

| Gesto | Função |
|------|------|
| Apenas dedo indicador levantado | Desenhar |
| Indicador e médio levantados | Trocar cor |
| Mão aberta | Limpar o canvas |

O movimento do dedo indicador é suavizado utilizando interpolação para reduzir tremores e tornar o traço mais natural.

## Instalação

Clone o repositório:

```bash
git clone https://github.com/LipeSoaress/Air-Draw.git
```

Entre na pasta do projeto:

```bash
cd Air-Draw
```

Instale as dependências:

```bash
pip install -r requirements.txt
```

## Executando o projeto

Execute o arquivo principal:

```bash
python main.py
```
A webcam será aberta e o sistema começará a detectar a mão automaticamente.

## Considerações finais

Este projeto foi desenvolvido como forma de explorar conceitos de visão computacional, rastreamento de mãos e interação humano-computador utilizando Python.

O objetivo foi criar uma aplicação simples, porém funcional, que demonstra como bibliotecas como OpenCV e MediaPipe podem ser utilizadas para desenvolver interfaces interativas baseadas em gestos.

Sinta-se à vontade para estudar o código, sugerir melhorias ou adaptar o projeto para novas ideias.
