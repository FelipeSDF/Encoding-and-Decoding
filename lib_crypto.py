# lib_crypto.py
import json
import hashlib
from datetime import datetime, timedelta, timezone
from jose import jwt, JWTError

class CryptoManager:
    """
    Gerencia os processos de encriptação (César) e autenticação (JWT).
    """
    def __init__(self, caesar_key: int, jwt_secret: str, issuer: str):
        self.caesar_key = caesar_key
        self.jwt_secret = jwt_secret
        self.issuer = issuer # Identificador de quem está emitindo (ex: "COMAE")
        self.algorithm = "HS256"
        self.delimiter = "-"

    def encrypt(self, message: str) -> str:
        """
        Cifra a mensagem com César e a empacota com um JWT assinado.
        """
        # 1. Cifra o conteúdo da mensagem como antes
        processed_message = message.upper().replace(' ', '%20%')
        encrypted_chars = [chr(ord(char) + self.caesar_key) for char in processed_message]
        binary_list = [bin(ord(char))[2:] for char in encrypted_chars]
        payload_cifrado = self.delimiter.join(binary_list)

        # 2. Cria um hash do conteúdo cifrado para garantir a integridade
        payload_hash = hashlib.sha256(payload_cifrado.encode()).hexdigest()

        # 3. Cria as "claims" (informações) para o JWT
        claims = {
            "iss": self.issuer,  # Issuer (emissor)
            "sub": "Mensagem Militar Teste", # Subject (assunto)
            "iat": datetime.now(timezone.utc), # Issued At (data de emissão)
            "exp": datetime.now(timezone.utc) + timedelta(hours=1), # Expiration (expira em 1h)
            "msg_hash": payload_hash # Hash do conteúdo, ligando o token a esta mensagem específica
        }

        # 4. Cria o JWT, assinando as claims com o segredo
        token = jwt.encode(claims, self.jwt_secret, algorithm=self.algorithm)

        # 5. Empacota tudo em um objeto JSON
        final_package = {
            "token_autenticacao": token,
            "payload_cifrado": payload_cifrado
        }
        
        return json.dumps(final_package, indent=2)

    def decrypt(self, encoded_package_str: str):
        """
        Verifica o JWT e, se for válido, decifra o conteúdo.
        Retorna uma tupla: (remetente_autenticado, mensagem_original)
        """
        # 1. Desempacota o JSON
        package = json.loads(encoded_package_str)
        token = package["token_autenticacao"]
        payload_cifrado = package["payload_cifrado"]

        # 2. VERIFICA O TOKEN. Se a assinatura for inválida, gera uma exceção.
        # Esta é a etapa de autenticação crucial.
        decoded_claims = jwt.decode(token, self.jwt_secret, algorithms=[self.algorithm], issuer=self.issuer)
        
        # 3. VERIFICA A INTEGRIDADE. Compara o hash do payload recebido com o hash no token.
        received_hash = hashlib.sha256(payload_cifrado.encode()).hexdigest()
        if received_hash != decoded_claims["msg_hash"]:
            raise JWTError("Corrupção de dados: O hash do payload não corresponde ao do token.")

        # 4. Se tudo estiver OK, decifra o payload
        binary_list = payload_cifrado.strip().split(self.delimiter)
        encrypted_chars = [chr(int(b, 2)) for b in binary_list]
        decrypted_chars = [chr(ord(char) - self.caesar_key) for char in encrypted_chars]
        
        processed_message = "".join(decrypted_chars)
        original_message = processed_message.replace('%20%', ' ')
        
        # Retorna o emissor autenticado (do token) e a mensagem
        return decoded_claims["iss"], original_message