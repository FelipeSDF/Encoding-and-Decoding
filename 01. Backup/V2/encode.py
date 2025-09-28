# encode.py
from lib_crypto import CryptoManager

# --- CONFIGURAÇÃO DE SEGURANÇA ---
# Chave para a Cifra de César (confidencialidade)
CHAVE_SECRETA_CESAR = 3
CHAVE_SECRETA_JWT = "4e6f7373612d43686176652d53757065722d536567757261"
REMETENTE = "Cristian" # Comando de Operações Terrestres
# Segredo para assinar o JWT (autenticidade e integridade)
# EM UM SISTEMA REAL, ISSO DEVE SER LONGO, ALEATÓRIO E VIVER EM UM AMBIENTE SEGURO.
# Identificador de quem está enviando a mensagem

def main():
    print(f"--- MÓDULO DE ENCRIPTAÇÃO E ASSINATURA (REMETENTE: {REMETENTE}) ---")
    
    crypto = CryptoManager(
        caesar_key=CHAVE_SECRETA_CESAR,
        jwt_secret=CHAVE_SECRETA_JWT,
        issuer=REMETENTE
    )
    
    mensagem = input("Digite a mensagem para encriptar e assinar: ")
    
    pacote_seguro = crypto.encrypt(mensagem)
    
    print("\n✅ PACOTE SEGURO GERADO COM SUCESSO!")
    print("Copie o bloco JSON abaixo para usar no decodificador:")
    print("-" * 70)
    print(pacote_seguro)
    print("-" * 70)

if __name__ == "__main__":
    main()