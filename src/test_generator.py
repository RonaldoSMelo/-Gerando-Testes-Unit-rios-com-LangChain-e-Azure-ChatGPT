"""
Gerador automático de testes unitários usando LangChain e Azure ChatGPT
"""
import os
import re
from typing import List, Dict, Optional, Tuple
from pathlib import Path

from langchain_openai import AzureChatOpenAI, ChatOpenAI
from langchain.schema import HumanMessage, SystemMessage
from langchain.prompts import ChatPromptTemplate

from .config import config


class UnitTestGenerator:
    """Classe principal para geração automática de testes unitários"""
    
    def __init__(self, model_name: str = "gpt-4", temperature: float = 0.1):
        """
        Inicializa o gerador de testes
        
        Args:
            model_name: Nome do modelo a ser usado
            temperature: Temperatura para geração (0.0 = determinístico, 1.0 = criativo)
        """
        self.model_name = model_name
        self.temperature = temperature
        self.llm = self._initialize_llm()
        
        # Template do prompt para geração de testes
        self.test_prompt_template = ChatPromptTemplate.from_messages([
            ("system", self._get_system_prompt()),
            ("human", self._get_human_prompt())
        ])
    
    def _initialize_llm(self):
        """Inicializa o modelo de linguagem baseado na configuração disponível"""
        provider = config.get_available_provider()
        
        if provider == "azure":
            azure_config = config.get_azure_config()
            return AzureChatOpenAI(
                **azure_config,
                model_name=self.model_name,
                temperature=self.temperature
            )
        elif provider == "openai":
            openai_config = config.get_openai_config()
            return ChatOpenAI(
                **openai_config,
                model_name=self.model_name,
                temperature=self.temperature
            )
        else:
            raise ValueError(
                "Nenhuma configuração de API válida encontrada. "
                "Configure AZURE_OPENAI_* ou OPENAI_API_KEY no arquivo .env"
            )
    
    def _get_system_prompt(self) -> str:
        """Retorna o prompt do sistema para geração de testes"""
        return """Você é um especialista em testes unitários Python. Sua tarefa é gerar testes unitários completos e bem estruturados para o código fornecido.

REGRAS IMPORTANTES:
1. Use pytest como framework de teste
2. Inclua imports necessários (pytest, unittest.mock se necessário)
3. Crie testes para todos os métodos públicos
4. Teste casos de sucesso e falha
5. Use fixtures quando apropriado
6. Inclua docstrings nos testes
7. Use nomes descritivos para os testes
8. Teste edge cases e validações
9. Use mocks para dependências externas
10. Retorne APENAS o código Python dos testes, sem explicações adicionais

FORMATO DE SAÍDA:
- Código Python limpo e bem formatado
- Imports no topo
- Classes de teste com nomes descritivos
- Métodos de teste com nomes que descrevem o cenário
- Comentários quando necessário para clareza"""
    
    def _get_human_prompt(self) -> str:
        """Retorna o template do prompt humano"""
        return """Analise o seguinte código Python e gere testes unitários completos:

CÓDIGO A SER TESTADO:
```python
{code}

IMPORTS DO CÓDIGO:
{imports}

CONTEXTO ADICIONAL:
{context}

Gere testes unitários seguindo as regras especificadas. Foque em:
- Cobertura completa de funcionalidades
- Casos de teste realistas
- Tratamento de erros
- Validações de entrada
- Comportamento esperado vs inesperado"""
    
    def _extract_imports(self, code: str) -> List[str]:
        """Extrai imports do código Python"""
        import_pattern = r'^(?:from\s+\S+\s+)?import\s+.*$'
        imports = []
        
        for line in code.split('\n'):
            line = line.strip()
            if re.match(import_pattern, line):
                imports.append(line)
        
        return imports
    
    def _clean_code(self, code: str) -> str:
        """Remove comentários e linhas vazias desnecessárias do código"""
        lines = code.split('\n')
        cleaned_lines = []
        
        for line in lines:
            stripped = line.strip()
            # Mantém imports, definições de classe/função e código não vazio
            if (stripped.startswith(('import ', 'from ')) or 
                stripped.startswith(('class ', 'def ')) or 
                (stripped and not stripped.startswith('#'))):
                cleaned_lines.append(line)
        
        return '\n'.join(cleaned_lines)
    
    def generate_tests(self, 
                      code: str, 
                      context: str = "",
                      output_file: Optional[str] = None) -> str:
        """
        Gera testes unitários para o código fornecido
        
        Args:
            code: Código Python para o qual gerar testes
            context: Contexto adicional sobre o código
            output_file: Arquivo para salvar os testes gerados
            
        Returns:
            Código dos testes unitários gerados
        """
        try:
            # Limpa e prepara o código
            cleaned_code = self._clean_code(code)
            imports = self._extract_imports(cleaned_code)
            
            # Prepara o prompt
            prompt = self.test_prompt_template.format_messages(
                code=cleaned_code,
                imports='\n'.join(imports) if imports else "Nenhum import específico",
                context=context or "Nenhum contexto adicional fornecido"
            )
            
            # Gera os testes
            response = self.llm.invoke(prompt)
            test_code = response.content
            
            # Salva em arquivo se especificado
            if output_file:
                self._save_tests_to_file(test_code, output_file)
            
            return test_code
            
        except Exception as e:
            raise Exception(f"Erro ao gerar testes: {str(e)}")
    
    def _save_tests_to_file(self, test_code: str, output_file: str):
        """Salva os testes gerados em um arquivo"""
        output_path = Path(output_file)
        output_path.parent.mkdir(parents=True, exist_ok=True)
        
        with open(output_path, 'w', encoding='utf-8') as f:
            f.write(test_code)
    
    def generate_tests_from_file(self, 
                                source_file: str, 
                                output_file: Optional[str] = None,
                                context: str = "") -> str:
        """
        Gera testes unitários a partir de um arquivo Python
        
        Args:
            source_file: Caminho para o arquivo Python
            output_file: Caminho para salvar os testes (opcional)
            context: Contexto adicional
            
        Returns:
            Código dos testes unitários gerados
        """
        try:
            with open(source_file, 'r', encoding='utf-8') as f:
                code = f.read()
            
            # Se não especificado, gera nome do arquivo de teste
            if not output_file:
                source_path = Path(source_file)
                output_file = f"generated_tests/test_{source_path.stem}.py"
            
            return self.generate_tests(code, context, output_file)
            
        except FileNotFoundError:
            raise FileNotFoundError(f"Arquivo não encontrado: {source_file}")
        except Exception as e:
            raise Exception(f"Erro ao processar arquivo: {str(e)}")
    
    def batch_generate_tests(self, 
                           source_directory: str,
                           output_directory: str = "generated_tests",
                           file_pattern: str = "*.py") -> Dict[str, str]:
        """
        Gera testes para múltiplos arquivos em lote
        
        Args:
            source_directory: Diretório com arquivos Python
            output_directory: Diretório para salvar os testes
            file_pattern: Padrão de arquivos para processar
            
        Returns:
            Dicionário com arquivo original -> código dos testes
        """
        source_path = Path(source_directory)
        output_path = Path(output_directory)
        output_path.mkdir(parents=True, exist_ok=True)
        
        results = {}
        
        for file_path in source_path.glob(file_pattern):
            if file_path.name.startswith('test_') or file_path.name.startswith('__'):
                continue  # Pula arquivos de teste e __init__.py
            
            try:
                output_file = output_path / f"test_{file_path.stem}.py"
                test_code = self.generate_tests_from_file(
                    str(file_path), 
                    str(output_file)
                )
                results[str(file_path)] = test_code
                print(f"✓ Testes gerados para: {file_path.name}")
                
            except Exception as e:
                print(f"✗ Erro ao processar {file_path.name}: {str(e)}")
                results[str(file_path)] = f"ERRO: {str(e)}"
        
        return results
    
    def get_test_coverage_suggestions(self, code: str) -> List[str]:
        """
        Gera sugestões para melhorar a cobertura de testes
        
        Args:
            code: Código Python para analisar
            
        Returns:
            Lista de sugestões para cobertura de testes
        """
        suggestions = []
        
        # Analisa funções e classes
        functions = re.findall(r'def\s+(\w+)\s*\(', code)
        classes = re.findall(r'class\s+(\w+)', code)
        
        if functions:
            suggestions.append(f"Considere testar todas as {len(functions)} funções encontradas")
        
        if classes:
            suggestions.append(f"Considere testar todos os métodos das {len(classes)} classes encontradas")
        
        # Verifica tratamento de exceções
        if 'try:' in code and 'except' in code:
            suggestions.append("Teste cenários de exceção e tratamento de erros")
        
        # Verifica validações
        if any(keyword in code for keyword in ['if', 'assert', 'raise']):
            suggestions.append("Teste diferentes caminhos condicionais e validações")
        
        return suggestions
