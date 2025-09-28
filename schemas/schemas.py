# schemas.py
from pydantic import BaseModel

# --- Modelos para Requisições (o que o cliente envia) ---

class MessageRequest(BaseModel):
    """Modelo para uma simples mensagem de texto."""
    message: str

class EncodedPackageRequest(BaseModel):
    """Modelo para o pacote seguro que será decodificado."""
    token_autenticacao: str
    payload_cifrado: str

# --- Modelos para Respostas (o que a API retorna) ---

class EncodedResponse(BaseModel):
    """A resposta do endpoint de encode."""
    token_autenticacao: str
    payload_cifrado: str

class DecodedResponse(BaseModel):
    """A resposta do endpoint de decode."""
    remetente_autenticado: str
    mensagem_original: str