# main.py
import json
from fastapi import FastAPI, HTTPException
from jose import JWTError

# Importa nossas classes e configurações
from lib_crypto import CryptoManager
import schemas
import config

# Cria a instância da aplicação FastAPI
app = FastAPI(
    title="API de Mensagens Seguras",
    description="Uma API para codificar e decodificar mensagens militares de teste.",
    version="1.0.0"
)

# Cria uma instância única do nosso gerenciador de criptografia
crypto_manager = CryptoManager(
    caesar_key=config.CAESAR_KEY,
    jwt_secret=config.JWT_SECRET,
    issuer=config.JWT_ISSUER
)


@app.post("/encode", response_model=schemas.EncodedResponse, summary="Codifica e assina uma mensagem")
async def encode_message(request: schemas.MessageRequest):
    """
    Recebe uma mensagem de texto simples, a encripta com a Cifra de César
    e a assina com um JWT para garantir autenticidade e integridade.
    """
    try:
        pacote_seguro_str = crypto_manager.encrypt(request.message)
        # O método retorna uma string JSON, precisamos convertê-la de volta para um dict
        # para que o FastAPI possa enviá-la corretamente como JSON.
        return json.loads(pacote_seguro_str)
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Erro interno ao codificar: {e}")


@app.post("/decode", response_model=schemas.DecodedResponse, summary="Decodifica e verifica uma mensagem")
async def decode_message(request: schemas.EncodedPackageRequest):
    """
    Recebe um pacote seguro (token + payload), verifica a assinatura do JWT
    e, se for válida, decifra a mensagem para retornar o conteúdo original.
    """
    try:
        # O método de decriptografia espera uma string JSON, então convertemos o request para isso.
        pacote_seguro_str = request.json()
        
        remetente, mensagem = crypto_manager.decrypt(pacote_seguro_str)
        
        return schemas.DecodedResponse(
            remetente_autenticado=remetente,
            mensagem_original=mensagem
        )
    except JWTError as e:
        # Se o token for inválido, expirado ou a assinatura não bater, retorna 401 Unauthorized
        raise HTTPException(status_code=401, detail=f"Token inválido ou não autorizado: {e}")
    except Exception as e:
        # Para outros erros (ex: JSON mal formado, payload corrompido)
        raise HTTPException(status_code=400, detail=f"Erro na decodificação do pacote: {e}")


@app.get("/", summary="Verificação de status da API")
async def read_root():
    """Endpoint raiz para verificar se a API está online."""
    return {"status": "API de Mensagens Seguras está operacional"}