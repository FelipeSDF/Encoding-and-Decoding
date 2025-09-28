# decode.py
from lib_crypto import CryptoManager
from jose import JWTError
import pyperclip  # Importamos a nova biblioteca
import sys

# --- CONFIGURAÇÃO DE SEGURANÇA ---
# (Permanece a mesma)
CHAVE_SECRETA_CESAR = 3
CHAVE_SECRETA_JWT = "4e6f7373612d43686176652d53757065722d536567757261"
REMETENTE_ESPERADO = "Cristian"

def main():
    print(f"--- MÓDULO DE DECODIFICAÇÃO E VERIFICAÇÃO (ESPERANDO REMETENTE: {REMETENTE_ESPERADO}) ---")
    
    # Nova lógica de entrada de dados - muito mais fácil!
    try:
        print("\nLendo pacote seguro da sua área de transferência (clipboard)...")
        pacote_str = pyperclip.paste()
        
        if not pacote_str or not pacote_str.strip():
            print("\n❌ Erro: Sua área de transferência está vazia.")
            print("   Copie o bloco JSON gerado pelo encode.py antes de executar este script.")
            return

    except pyperclip.PyperclipException:
        print("\n❌ Erro: Não foi possível acessar a área de transferência.")
        print("   Certifique-se de que o pyperclip está instalado ('pip install pyperclip') e que você está em um ambiente com interface gráfica.")
        return
        
    crypto = CryptoManager(
        caesar_key=CHAVE_SECRETA_CESAR,
        jwt_secret=CHAVE_SECRETA_JWT,
        issuer=REMETENTE_ESPERADO
    )
        
    try:
        remetente, mensagem = crypto.decrypt(pacote_str)
        
        print("\n✅ VERIFICAÇÃO BEM-SUCEDIDA!")
        print(f"   Remetente Autenticado: {remetente}")
        print("\n--- MENSAGEM ORIGINAL RECUPERADA ---")
        print(f"   '{mensagem}'")
        print("-" * 50)

    except JWTError as e:
        print("\n❌ ALERTA DE SEGURANÇA! A MENSAGEM NÃO PÔDE SER VERIFICADA!")
        print(f"   Motivo: {e}")
        print("   A mensagem pode ser FALSA, CORROMPIDA ou ter EXPIRADO.")
    except Exception as e:
        print(f"\n❌ Ocorreu um erro ao processar a mensagem: {e}")

if __name__ == "__main__":
    main()