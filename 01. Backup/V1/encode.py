# encode.py
from lib_crypto import CryptoManager

# --- CONFIGURAÇÃO ---
CHAVE_SECRETA = 3

def main():
    """Função principal para o processo de encoding."""
    print("--- MÓDULO DE ENCRIPTAÇÃO COM ÁRVORE PÓS-ORDEM ---")
    
    crypto = CryptoManager(key=CHAVE_SECRETA)
    
    mensagem = input("Digite a mensagem para encriptar: ")
    
    string_final = crypto.encrypt(mensagem)
    
    print("\n✅ MENSAGEM CODIFICADA COM SUCESSO!")
    print("Copie a linha de código abaixo para usar no decodificador:")
    print("-" * 70)
    print(string_final)
    print("-" * 70)

if __name__ == "__main__":
    main()