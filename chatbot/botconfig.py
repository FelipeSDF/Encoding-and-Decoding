import os
import json
from dotenv import load_dotenv
import google.generativeai as genai

class AIConfig:
    def __init__(self):
        """
        Inicializa e configura todos os recursos da IA que serão compartilhados.
        """
        # 1. Configuração da API
        load_dotenv()
        api_key = os.getenv('GOOGLE_API_KEY')
        if not api_key:
            raise ValueError("API Key do Google não encontrada. Verifique seu arquivo .env")
        genai.configure(api_key=api_key)

        # 2. Configurações de Geração e Segurança
        generation_config = {
            "candidate_count": 1,
            "temperature": 0.5,
        }
        
        # Ajustado para o formato de lista de dicionários esperado pela API
        safety_settings = [
            {"category": "HARM_CATEGORY_HARASSMENT", "threshold": "BLOCK_NONE"},
            {"category": "HARM_CATEGORY_HATE_SPEECH", "threshold": "BLOCK_NONE"},
            {"category": "HARM_CATEGORY_SEXUALLY_EXPLICIT", "threshold": "BLOCK_NONE"},
            {"category": "HARM_CATEGORY_DANGEROUS_CONTENT", "threshold": "BLOCK_NONE"},
        ]

        # 3. Carregamento do Comportamento Base
        # É melhor carregar de um arquivo para manter o código limpo.
        self.basicComportament = self._load_json('./database/base_comportamento.json')
        
        # 4. Inicialização do Modelo
        # Nota: 'gemini-2.0-flash' não existe, usei um modelo válido como 'gemini-1.5-flash-latest'.
        self.model = genai.GenerativeModel(
            model_name='gemini-2.0-flash',
            generation_config=generation_config,
            safety_settings=safety_settings
        )
        print("✅ Configuração da IA e modelo base carregados.")

    def _load_json(self, file_path):
        """Função auxiliar para carregar o JSON do comportamento base."""
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                return json.load(f)
        except (FileNotFoundError, json.JSONDecodeError) as e:
            print(f"❌ Erro crítico ao carregar comportamento base '{file_path}': {e}")
            return []

    def list_models(self):
        """Lista os modelos disponíveis."""
        print("Modelos disponíveis para geração de conteúdo:")
        for model in genai.list_models():
            if 'generateContent' in model.supported_generation_methods:
                print(f"-> {model.name}")

# Cria uma instância única que será importada por outros arquivos.
# Este é o padrão Singleton, garantindo que a configuração seja feita apenas uma vez.
AI = AIConfig()