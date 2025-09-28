# main.py
import json
from fastapi import FastAPI, HTTPException
from jose import JWTError

# Importa nossas classes e configurações
from lib_crypto import CryptoManager
from chatbot import Bot # <-- Importa a classe do Bot
import schemas
import config

# Cria a instância da aplicação FastAPI
app = FastAPI(
    title="API de Mensagens Seguras com ChatBot",
    description="Uma API para conversar de forma segura com um assistente de IA.",
    version="2.0.0"
)

# --- INICIALIZAÇÃO DOS SERVIÇOS ---

# Instancia o gerenciador de criptografia
crypto_manager = CryptoManager(
    caesar_key=config.CAESAR_KEY,
    jwt_secret=config.JWT_SECRET,
    issuer=config.JWT_ISSUER
)

# Instancia o Bot na inicialização da API.
# NOTA: Esta abordagem cria UM ÚNICO bot compartilhado por todos os usuários.
# Para múltiplos usuários com conversas separadas, seria necessário um gerenciamento de sessões.
print("INFO:     Inicializando a instância do Bot...")
bot_instance = Bot(persona_path='./database/Personalidade.json')
if bot_instance.session:
    print("INFO:     Instância do Bot pronta para uso.")
else:
    print("ERRO:     Falha ao inicializar a instância do Bot.")


# --- ENDPOINTS DA API ---

@app.get("/", summary="Verificação de status da API")
async def read_root():
    return {"status": "API de Mensagens Seguras com ChatBot está operacional"}

@app.post("/encode", response_model=schemas.EncodedResponse, summary="Codifica e assina uma mensagem")
async def encode_message(request: schemas.MessageRequest):
    pacote_seguro_str = crypto_manager.encrypt(request.message)
    return json.loads(pacote_seguro_str)


@app.post("/decode", response_model=schemas.DecodedResponse, summary="Decodifica e verifica uma mensagem")
async def decode_message(request: schemas.EncodedPackageRequest):
    try:
        pacote_seguro_str = request.json()
        remetente, mensagem = crypto_manager.decrypt(pacote_seguro_str)
        return schemas.DecodedResponse(remetente_autenticado=remetente, mensagem_original=mensagem)
    except JWTError as e:
        raise HTTPException(status_code=401, detail=f"Token inválido ou não autorizado: {e}")
    except Exception as e:
        raise HTTPException(status_code=400, detail=f"Erro na decodificação do pacote: {e}")


# --- NOVO ENDPOINT DE CHAT SEGURO ---

@app.post("/chat/secure", response_model=schemas.EncodedResponse, summary="Envia uma mensagem segura para o ChatBot")
async def secure_chat(request: schemas.EncodedPackageRequest):
    """
    Fluxo completo: Recebe um pacote seguro, decripta, envia para a IA,
    recebe a resposta da IA, encripta a resposta e a retorna.
    """
    # 1. Decriptar e verificar a mensagem do usuário
    try:
        pacote_usuario_str = request.json()
        remetente, mensagem_usuario = crypto_manager.decrypt(pacote_usuario_str)
        print(f"INFO:     Mensagem recebida de '{remetente}': '{mensagem_usuario}'")
    except Exception as e:
        raise HTTPException(status_code=401, detail=f"Falha na autenticação/decriptação da sua mensagem: {e}")
    
    # 2. Enviar a mensagem decriptada para o Bot e obter a resposta
    if not bot_instance.session:
        raise HTTPException(status_code=503, detail="Serviço de IA indisponível no momento.")
        
    resposta_bot = bot_instance.get_response(mensagem_usuario)
    print(f"INFO:     Resposta do Bot: '{resposta_bot}'")
    
    # 3. Encriptar e assinar a resposta do Bot antes de enviar de volta
    try:
        pacote_resposta_str = crypto_manager.encrypt(resposta_bot)
        return json.loads(pacote_resposta_str)
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Erro ao encriptar a resposta do bot: {e}")