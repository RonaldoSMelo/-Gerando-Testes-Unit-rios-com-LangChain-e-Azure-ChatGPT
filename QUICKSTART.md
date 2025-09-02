# 🚀 Guia de Início Rápido

## ⚡ Execução em 3 Passos

### 1. Instalar Dependências
```bash
pip install -r requirements.txt
```

### 2. Configurar Credenciais
```bash
# Copie o arquivo de exemplo
cp config.env.example config.env

# Edite com suas credenciais (Azure OpenAI ou OpenAI)
# AZURE_OPENAI_API_KEY=sua_chave_aqui
# AZURE_OPENAI_ENDPOINT=https://seu-recurso.openai.azure.com/
```

### 3. Executar Demonstração
```bash
python demo.py
```

## 🎯 Uso Rápido

### Gerar Testes para um Arquivo
```python
from src.test_generator import UnitTestGenerator

generator = UnitTestGenerator()
test_code = generator.generate_tests_from_file("examples/calculator.py")
print(test_code)
```

### Gerar Testes em Lote
```python
results = generator.batch_generate_tests("examples/", "generated_tests/")
```

### Executar Testes Gerados
```bash
python -m pytest generated_tests/ -v
```

## 📁 Estrutura Rápida

```
📁 projeto/
├── 📁 src/                    # Código principal
├── 📁 examples/              # Exemplos para testar
├── 📁 generated_tests/       # Testes gerados
├── demo.py                   # Demonstração completa
├── config.env.example       # Configuração
└── README.md                # Documentação completa
```

## 🔧 Solução Rápida de Problemas

**Erro de configuração?**
- Verifique se `config.env` existe e tem as credenciais corretas

**Erro de importação?**
- Execute: `pip install -r requirements.txt`

**Testes não funcionam?**
- Execute: `python demo.py` para regenerar

## 📚 Próximos Passos

1. Leia o [README.md](README.md) completo
2. Explore os exemplos em `examples/`
3. Customize os prompts em `src/test_generator.py`
4. Adicione seus próprios exemplos

---

**🎉 Pronto! Você está gerando testes unitários com IA!**
