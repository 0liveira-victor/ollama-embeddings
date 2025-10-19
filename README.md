# Projeto de Geração de Embeddings com Ollama e Python

Este repositório contém o código-fonte para a atividade que visa demonstrar a instalação e operação do Ollama localmente, bem como a geração de vetores de embeddings a partir de um texto simples utilizando Python.

## 1. Pré-requisitos

Para reproduzir este projeto, é necessário ter instalado e configurado:

1.  **Ollama:** O serviço deve estar instalado e rodando localmente (em `http://localhost:11434`).
2.  **Python 3.13.3^:** A linguagem de programação utilizada para execução do script.
3.  **Dependências Python:** A biblioteca oficial do `Ollama`.

## 2. Instruções de Reprodução (Passo a Passo)

Siga os passos abaixo para preparar e executar o ambiente.

### Passo 2.1: Instalação e Preparação do Ollama

1.  **Instale o Ollama:**
    Siga as instruções oficiais no [site do Ollama](https://ollama.com/download) para o seu sistema operacional.
2.  **Inicie o Serviço Ollama:**
    * No macOS/Windows, o serviço geralmente inicia automaticamente.
    * No Linux, pode ser necessário rodar no terminal: `ollama serve`
3.  **Baixe o Modelo de Embedding:**
    Utilizaremos o modelo leve **`all-minilm`** para garantir rapidez.
    ```bash
    ollama pull all-minilm
    ```
    *Confirme que o serviço está ativo e o modelo foi baixado antes de prosseguir.*

### Passo 2.2: Configuração do Ambiente Python

1.  **Clone o Repositório:**
    ```bash
    git clone git@github.com:0liveira-victor/ollama-embeddings.git
    cd ollama-embeddings
    ```
2.  **Instale as Dependências Python:**
    Precisamos apenas da biblioteca `ollama`.
    ```bash
    pip install ollama
    ```

### Passo 2.3: Execução do Script

Execute o script Python para gerar os embeddings:

```bash
python main.py
```

Vídeo demonstrativo: [Link para o vídeo](https://www.loom.com/share/28d2101f5dde4ce3936f90c9948c8523?sid=065da9bf-ddf9-4e13-baa7-6acec5a06ee0)