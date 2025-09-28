# Versão Corrigida 2.0

import json
import locale
import datetime
from chatbot.botconfig import AI

class Bot():
    def __init__(self, persona_path):
        self.model = AI.model
        self.session = None
        self.initial_greeting = "Erro: Persona não gerada."
        self.generatePerson(persona_path)
    
    # ... (os métodos _load_json e _inject_dynamic_context não precisam de alteração) ...
    def _load_json(self, file_path):
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                return json.load(f)
        except (FileNotFoundError, json.JSONDecodeError) as e:
            print(f"Erro ao carregar o arquivo da persona '{file_path}': {e}")
            return None

    def _inject_dynamic_context(self, history_template):
        try:
            locale.setlocale(locale.LC_TIME, 'pt_BR.UTF-8')
        except locale.Error:
            print("Aviso: Localidade 'pt_BR.UTF-8' não encontrada. O dia da semana pode aparecer em inglês.")
            pass
        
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
        persona_data = self._load_json(persona_path)
        
        if not persona_data or not hasattr(AI, 'basicComportament') or not AI.basicComportament:
            print("Não foi possível gerar a persona devido a erro no carregamento de arquivos de configuração.")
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
        
        # --- PONTO CRÍTICO DE DEBUG ---
        print("DEBUG: Tentando iniciar a sessão de chat com a IA...")
        self.session = self.model.start_chat(history=historico_final)
        
        # CORREÇÃO 1: Adicionando verificação para garantir que a sessão foi criada
        if self.session is None:
            print("DEBUG: ERRO CRÍTICO! A sessão de chat não foi criada (self.session é None). Verifique suas chaves de API e configurações.")
            return

        print("DEBUG: Sessão de chat criada com sucesso.")
        
        # CORREÇÃO 2: Garantir que pegamos o atributo .text da saudação
        try:
            self.initial_greeting = self.session.history[1].parts[0].text
        except (IndexError, AttributeError) as e:
            print(f"DEBUG: ERRO ao extrair a saudação inicial do histórico: {e}")
            self.initial_greeting = "Olá! Tive um problema ao gerar minha saudação, mas estou pronto para ajudar."


    def start_conversation(self):
        if not self.session:
            print("A sessão de chat não foi iniciada. Verifique os logs de erro acima.")
            return

        print(f"\nCarlos: {self.initial_greeting}")
        
        # CORREÇÃO 3: Removido o 'with self.session:' que é desnecessário e incorreto
        while True:
            try:
                prompt = input("Você: ")
                if prompt.lower() in ['sair', 'fim', 'exit']:
                    print("\nCarlos: Agradeço o contato. Tenha um ótimo dia!")
                    break
                
                response = self.session.send_message(prompt)
                print(f"Carlos: {response.text}")

            except KeyboardInterrupt: # Permite sair com Ctrl+C
                print("\n\nCarlos: Conversa encerrada. Até logo!")
                break


if __name__ == '__main__':
    bot_farmacia = Bot(persona_path='D:/projetos/faculdade/marcio/Encoding and Decoding/chatbot/database/Farmaceutico.json')
    # Só tenta iniciar a conversa se a sessão foi criada com sucesso
    if bot_farmacia.session:
        bot_farmacia.start_conversation()