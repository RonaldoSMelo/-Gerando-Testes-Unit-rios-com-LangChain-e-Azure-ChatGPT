# 🤖 Gerador Automático de Testes Unitários

**Automatização da criação de testes unitários utilizando LangChain e Azure ChatGPT**

Este projeto demonstra como utilizar modelos de linguagem (LLMs) para gerar automaticamente testes unitários completos e bem estruturados para código Python, utilizando a biblioteca LangChain e o Azure OpenAI (ChatGPT).

## 📋 Objetivos de Aprendizagem

Ao concluir este projeto, você será capaz de:

- ✅ Aplicar os conceitos de LangChain em um ambiente prático
- ✅ Documentar processos técnicos de forma clara e estruturada
- ✅ Utilizar o GitHub como ferramenta para compartilhamento de documentação técnica
- ✅ Integrar Azure OpenAI com aplicações Python
- ✅ Automatizar a geração de testes unitários usando IA
- ✅ Implementar boas práticas de desenvolvimento e documentação

## 🏗️ Arquitetura do Projeto

```
📁 projeto/
├── 📁 src/                    # Código fonte principal
│   ├── __init__.py
│   ├── config.py             # Configuração Azure OpenAI
│   └── test_generator.py     # Classe principal do gerador
├── 📁 examples/              # Exemplos de código para testar
│   ├── __init__.py
│   ├── calculator.py         # Calculadora simples
│   └── user_manager.py       # Gerenciador de usuários
├── 📁 generated_tests/       # Testes gerados automaticamente
├── 📁 test_generator/        # Utilitários adicionais
├── demo.py                   # Script de demonstração
├── requirements.txt          # Dependências Python
├── config.env.example       # Exemplo de configuração
├── .gitignore              # Arquivos ignorados pelo Git
└── README.md               # Esta documentação
```

## 🚀 Instalação e Configuração

### 1. Pré-requisitos

- Python 3.8 ou superior
- Conta no Azure OpenAI ou OpenAI
- Git (para versionamento)

### 2. Clone o Repositório

```bash
git clone <url-do-repositorio>
cd -Gerando-Testes-Unit-rios-com-LangChain-e-Azure-ChatGPT
```

### 3. Instale as Dependências

```bash
pip install -r requirements.txt
```

### 4. Configure as Credenciais

#### Opção A: Azure OpenAI (Recomendado)

1. Copie o arquivo de exemplo:
```bash
cp config.env.example config.env
```

2. Edite o arquivo `config.env` com suas credenciais:
```env
AZURE_OPENAI_API_KEY=sua_chave_api_aqui
AZURE_OPENAI_ENDPOINT=https://seu-recurso.openai.azure.com/
AZURE_OPENAI_API_VERSION=2024-02-15-preview
AZURE_OPENAI_DEPLOYMENT_NAME=nome_do_seu_deployment
```

#### Opção B: OpenAI Padrão

```env
OPENAI_API_KEY=sua_chave_openai_aqui
```

### 5. Execute a Demonstração

```bash
python demo.py
```

## 🎯 Como Usar

### Uso Básico

```python
from src.test_generator import UnitTestGenerator

# Inicializa o gerador
generator = UnitTestGenerator()

# Gera testes para um arquivo
test_code = generator.generate_tests_from_file(
    source_file="examples/calculator.py",
    output_file="generated_tests/test_calculator.py"
)

print(test_code)
```

### Geração em Lote

```python
# Gera testes para todos os arquivos Python em um diretório
results = generator.batch_generate_tests(
    source_directory="examples",
    output_directory="generated_tests"
)
```

### Código Customizado

```python
# Gera testes para código fornecido diretamente
custom_code = """
def soma(a, b):
    return a + b
"""

test_code = generator.generate_tests(
    code=custom_code,
    context="Função simples de soma"
)
```

## 🔧 Funcionalidades

### ✨ Geração Inteligente de Testes

- **Cobertura Completa**: Gera testes para todos os métodos públicos
- **Casos de Sucesso e Falha**: Inclui testes para cenários positivos e negativos
- **Validações**: Testa edge cases e validações de entrada
- **Mocks**: Usa mocks para dependências externas quando necessário
- **Documentação**: Inclui docstrings descritivas nos testes

### 🎛️ Configuração Flexível

- **Múltiplos Provedores**: Suporte para Azure OpenAI e OpenAI
- **Modelos Configuráveis**: Escolha entre diferentes modelos (GPT-4, GPT-3.5, etc.)
- **Temperatura Ajustável**: Controle a criatividade vs determinismo
- **Templates Customizáveis**: Prompts otimizados para geração de testes

### 📊 Análise e Sugestões

- **Sugestões de Cobertura**: Identifica áreas que precisam de mais testes
- **Estatísticas**: Fornece métricas sobre o código analisado
- **Validação**: Verifica a qualidade dos testes gerados

## 📚 Exemplos Incluídos

### 1. Calculadora (`examples/calculator.py`)

Demonstra geração de testes para:
- Operações matemáticas básicas
- Tratamento de exceções (divisão por zero)
- Histórico de operações
- Classes com herança

### 2. Gerenciador de Usuários (`examples/user_manager.py`)

Demonstra geração de testes para:
- Validações de entrada
- Operações CRUD
- Busca e filtros
- Estatísticas e relatórios

## 🧪 Executando os Testes Gerados

```bash
# Executa todos os testes gerados
python -m pytest generated_tests/ -v

# Executa com cobertura
python -m pytest generated_tests/ --cov=examples --cov-report=html

# Executa um arquivo específico
python -m pytest generated_tests/test_calculator.py -v
```

## 🔍 Estrutura dos Testes Gerados

Os testes gerados seguem as melhores práticas:

```python
import pytest
from unittest.mock import Mock, patch
from examples.calculator import Calculator, AdvancedCalculator

class TestCalculator:
    """Testes para a classe Calculator"""
    
    def setup_method(self):
        """Configuração antes de cada teste"""
        self.calc = Calculator()
    
    def test_add_positive_numbers(self):
        """Testa soma de números positivos"""
        result = self.calc.add(2, 3)
        assert result == 5
    
    def test_add_negative_numbers(self):
        """Testa soma de números negativos"""
        result = self.calc.add(-2, -3)
        assert result == -5
    
    def test_divide_by_zero_raises_error(self):
        """Testa que divisão por zero gera exceção"""
        with pytest.raises(ValueError, match="Divisão por zero"):
            self.calc.divide(10, 0)
    
    # ... mais testes
```

## 🛠️ Desenvolvimento

### Estrutura do Código

- **`src/config.py`**: Configuração e validação de credenciais
- **`src/test_generator.py`**: Lógica principal de geração de testes
- **`demo.py`**: Script de demonstração interativo

### Adicionando Novos Exemplos

1. Crie um arquivo Python em `examples/`
2. Execute: `python demo.py`
3. Os testes serão gerados automaticamente em `generated_tests/`

### Customizando Prompts

Edite os métodos `_get_system_prompt()` e `_get_human_prompt()` em `test_generator.py` para personalizar a geração de testes.

## 📈 Métricas e Análise

O projeto inclui funcionalidades para análise de cobertura:

```python
# Obter sugestões de cobertura
suggestions = generator.get_test_coverage_suggestions(code)
for suggestion in suggestions:
    print(f"💡 {suggestion}")
```

## 🐛 Solução de Problemas

### Erro de Configuração

```
❌ ERRO: Nenhuma configuração de API encontrada!
```

**Solução**: Verifique se o arquivo `config.env` existe e contém as credenciais corretas.

### Erro de Importação

```
ModuleNotFoundError: No module named 'langchain'
```

**Solução**: Instale as dependências:
```bash
pip install -r requirements.txt
```

### Testes Falhando

**Possíveis causas**:
- Código de exemplo foi modificado
- Dependências não instaladas
- Configuração incorreta

**Solução**: Execute `python demo.py` para regenerar os testes.

## 🤝 Contribuição

1. Fork o projeto
2. Crie uma branch para sua feature (`git checkout -b feature/nova-funcionalidade`)
3. Commit suas mudanças (`git commit -am 'Adiciona nova funcionalidade'`)
4. Push para a branch (`git push origin feature/nova-funcionalidade`)
5. Abra um Pull Request

## 📄 Licença

Este projeto está sob a licença MIT. Veja o arquivo `LICENSE` para mais detalhes.

## 🙏 Agradecimentos

- [LangChain](https://langchain.com/) - Framework para aplicações com LLMs
- [Azure OpenAI](https://azure.microsoft.com/en-us/products/ai-services/openai-service) - Serviço de IA da Microsoft
- [pytest](https://pytest.org/) - Framework de testes Python



