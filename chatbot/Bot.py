# bot.py
import json
import locale
import datetime
from .botconfig import AI

class Bot():
    def __init__(self, persona_path):
        self.model = AI.model
        self.session = None
        self.initial_greeting = "Erro: Persona não gerada."
        # Mantemos toda a lógica de inicialização
        self.generatePerson(persona_path)
    
    # ... os métodos _load_json, _inject_dynamic_context e generatePerson ...
    # ... permanecem exatamente os mesmos que você já tem ...
    def _load_json(self, file_path):
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                return json.load(f)
        except (FileNotFoundError, json.JSONDecodeError) as e:
            print(f"Erro ao carregar o arquivo da persona '{file_path}': {e}")
            return None

    def _inject_dynamic_context(self, history_template):
        # (código omitido por brevidade, é o mesmo que você já tem)
        try:
            locale.setlocale(locale.LC_TIME, 'pt_BR.UTF-8')
        except locale.Error:
            pass # Continua sem a localidade
        agora = datetime.datetime.now()
        hora = agora.hour
        if 5 <= hora < 12: saudacao = "Bom dia"
        elif 12 <= hora < 18: saudacao = "Boa tarde"
        else: saudacao = "Boa noite"
        info_contexto = f"INFORMAÇÕES DE CONTEXTO: Hoje é {agora.strftime('%A, %d/%m/%Y')}, hora {agora.strftime('%H:%M')}."
        instrucao_saudacao = f"Inicie sua saudação com base no período atual ('{saudacao}')."
        history_template[0]['parts'].insert(0, instrucao_saudacao)
        history_template[0]['parts'].insert(0, info_contexto)
        history_template[1]['parts'][0] = history_template[1]['parts'][0].replace("Olá!", saudacao)
        return history_template

    def generatePerson(self, persona_path):
        # (código omitido por brevidade, é o mesmo que você já tem)
        persona_data = self._load_json(persona_path)
        if not persona_data or not hasattr(AI, 'basicComportament') or not AI.basicComportament:
            return
        regras_base = AI.basicComportament[0]['parts']
        regras_persona = persona_data[0]['parts']
        regras_combinadas = regras_base + regras_persona
        saudacao_modelo = persona_data[1]['parts']
        historico_combinado = [
            {"role": "user", "parts": regras_combinadas},
            {"role": "model", "parts": saudacao_modelo}
        ]
        historico_final = self._inject_dynamic_context(historico_combinado)
        self.session = self.model.start_chat(history=historico_final)
        if self.session:
            print("DEBUG: Sessão de chat com a IA criada com sucesso.")
            self.initial_greeting = self.session.history[1].parts[0].text
        else:
            print("DEBUG: ERRO CRÍTICO! A sessão de chat não foi criada.")

    # --- NOVO MÉTODO PARA A API ---
    def get_response(self, prompt: str) -> str:
        """
        Recebe uma mensagem (prompt), envia para a sessão de chat da IA,
        e retorna a resposta em texto. O histórico é salvo automaticamente na sessão.
        """
        if not self.session:
            return "Erro: A sessão de chat não está ativa."
        
        try:
            # Envia a mensagem para a IA
            response = self.session.send_message(prompt)
            return response.text
        except Exception as e:
            print(f"Erro ao comunicar com a IA: {e}")
            return "Desculpe, ocorreu um erro interno ao processar sua solicitação."