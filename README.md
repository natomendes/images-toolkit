# 🖼️ Kit de Ferramentas para Processamento de Imagens

Este projeto é uma ferramenta de linha de comando baseada em Python para processar imagens. Ele recebe um arquivo de imagem como entrada e gera uma versão em escala de cinza e outra em preto e branco, salvando-as em diretórios organizados.

## 📂 Estrutura do Projeto

```
.
├── __init__.py
├── .gitignore
├── requirements.txt
├── black_and_white/
│   └── image-1.jpg
├── grayscale/
│   └── image-1.jpg
└── original-images/
    └── image-1.jpg
```

-   **`__init__.py`**: O script principal que contém a lógica de processamento de imagem.
-   **`requirements.txt`**: Lista as bibliotecas Python necessárias para executar o script.
-   **`.gitignore`**: Especifica arquivos e diretórios a serem ignorados pelo Git, como a pasta do ambiente virtual (`.venv`).
-   **`original-images/`**: Um diretório para armazenar as imagens originais antes do processamento.
-   **`grayscale/`**: O diretório de saída onde as imagens em escala de cinza são salvas.
-   **`black_and_white/`**: O diretório de saída onde as imagens em preto e branco são salvas.

## ✨ Funcionalidades

-   Converte imagens para **escala de cinza**.
-   Converte imagens para **preto e branco**.
-   Interface de **linha de comando** simples e fácil de usar.
-   Cria automaticamente diretórios de saída para as imagens processadas.

## ⚙️ Requisitos

-   Python 3.x
-   As bibliotecas listadas em `requirements.txt`:
    -   `numpy`
    -   `Pillow`

## 🚀 Instalação

1.  **Clone o repositório:**
    ```bash
    git clone <url-do-repositorio>
    cd <diretorio-do-repositorio>
    ```

2.  **Crie e ative um ambiente virtual (recomendado):**
    ```bash
    python -m venv .venv
    source .venv/bin/activate  # No Windows, use `.venv\Scripts\activate`
    ```

3.  **Instale as dependências:**
    ```bash
    pip install -r requirements.txt
    ```

## ▶️ Como Executar

Para processar uma imagem, execute o script `__init__.py` a partir do seu terminal e forneça o caminho para a imagem que deseja processar.

### Sintaxe

```bash
python __init__.py <caminho_para_sua_imagem>
```

### Exemplo

Digamos que você tenha uma imagem chamada `minha_foto.jpg` dentro do diretório `original-images`. Você executaria o seguinte comando a partir da raiz do projeto:

```bash
python __init__.py original-images/minha_foto.jpg
```

O script irá então criar dois novos arquivos:

-   `grayscale/minha_foto.jpg`
-   `black_and_white/minha_foto.jpg`

Se os diretórios de saída não existirem, o script os criará automaticamente.
