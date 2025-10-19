import ollama
import sys

MODELO_EMBEDDING = "all-minilm"
TEXTO_EXEMPLO = "Olá, mundo!"

def gerar_e_exibir_embeddings(modelo: str, texto: str):
    print("--- INÍCIO DA GERAÇÃO DE EMBEDDINGS ---")
    print(f"Modelo a ser usado: {modelo}")
    print(f"Texto de entrada: {texto}\n")
    
    try:
        response = ollama.embeddings(
            model=modelo,
            prompt=texto
        )

        vetor_embeddings = response.get('embedding')
        
        if vetor_embeddings:
            tamanho_vetor = len(vetor_embeddings)
            
            print(f"✅ Geração de Embeddings BEM-SUCEDIDA.")
            print(f"Tamanho do Vetor (Dimensão): {tamanho_vetor}")
            print("\nPrimeiros 5 valores do Vetor:")
            print(vetor_embeddings[:5])
            
            print("\nÚltimos 5 valores do Vetor:")
            print(vetor_embeddings[-5:])
            
        else:
            print("⚠️ ERRO: A resposta do Ollama não continha o vetor 'embedding'.")
            sys.exit(1)

    except Exception as e:
        print(f"❌ ERRO ao conectar ou gerar embeddings com o Ollama: {e}")
        print("Verifique se o serviço Ollama está ativo em http://localhost:11434 e se o modelo foi baixado.")
        sys.exit(1)

if __name__ == "__main__":
    gerar_e_exibir_embeddings(MODELO_EMBEDDING, TEXTO_EXEMPLO)