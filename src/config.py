"""
Configuração para Azure OpenAI e LangChain
"""
import os
from dotenv import load_dotenv
from typing import Optional

# Carrega variáveis de ambiente do arquivo .env
load_dotenv()

class AzureOpenAIConfig:
    """Configuração para Azure OpenAI"""
    
    def __init__(self):
        self.api_key = os.getenv("AZURE_OPENAI_API_KEY")
        self.endpoint = os.getenv("AZURE_OPENAI_ENDPOINT")
        self.api_version = os.getenv("AZURE_OPENAI_API_VERSION", "2024-02-15-preview")
        self.deployment_name = os.getenv("AZURE_OPENAI_DEPLOYMENT_NAME")
        
        # Fallback para OpenAI padrão se Azure não estiver configurado
        self.openai_api_key = os.getenv("OPENAI_API_KEY")
    
    def validate_azure_config(self) -> bool:
        """Valida se a configuração do Azure OpenAI está completa"""
        required_fields = [
            self.api_key,
            self.endpoint,
            self.deployment_name
        ]
        return all(field is not None for field in required_fields)
    
    def validate_openai_config(self) -> bool:
        """Valida se a configuração do OpenAI está disponível"""
        return self.openai_api_key is not None
    
    def get_available_provider(self) -> str:
        """Retorna qual provedor está disponível"""
        if self.validate_azure_config():
            return "azure"
        elif self.validate_openai_config():
            return "openai"
        else:
            return "none"
    
    def get_azure_config(self) -> dict:
        """Retorna configuração do Azure OpenAI"""
        return {
            "api_key": self.api_key,
            "azure_endpoint": self.endpoint,
            "api_version": self.api_version,
            "azure_deployment": self.deployment_name
        }
    
    def get_openai_config(self) -> dict:
        """Retorna configuração do OpenAI"""
        return {
            "api_key": self.openai_api_key
        }

# Instância global da configuração
config = AzureOpenAIConfig()
