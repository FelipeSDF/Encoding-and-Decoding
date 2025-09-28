# decode.py
from lib_crypto import CryptoManager

# --- CONFIGURAÇÃO ---
CHAVE_SECRETA = 3

def main():
    """Função principal para o processo de decoding."""
    print("--- MÓDULO DE DECODIFICAÇÃO COM ÁRVORE PÓS-ORDEM ---")
    
    crypto = CryptoManager(key=CHAVE_SECRETA)
    
    string_codificada = input("Cole a mensagem codificada aqui: ")
    
    if not string_codificada:
        print("Erro: Nenhum dado inserido.")
        return
        
    try:
        mensagem_original = crypto.decrypt(string_codificada)
        print("\n✅ MENSAGEM ORIGINAL RECUPERADA COM SUCESSO:")
        print("-" * 50)
        print(mensagem_original)
        print("-" * 50)
    except (ValueError, TypeError):
        print("\n❌ Erro: A mensagem codificada parece estar em um formato inválido.")

if __name__ == "__main__":
    main()