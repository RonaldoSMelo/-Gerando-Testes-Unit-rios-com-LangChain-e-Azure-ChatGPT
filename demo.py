#!/usr/bin/env python3
"""
Script de demonstração para geração automática de testes unitários
usando LangChain e Azure ChatGPT
"""
import os
import sys
from pathlib import Path

# Adiciona o diretório src ao path para importar os módulos
sys.path.append(str(Path(__file__).parent / "src"))

from src.test_generator import UnitTestGenerator
from src.config import config


def print_banner():
    """Imprime banner do programa"""
    print("=" * 70)
    print("🤖 GERADOR AUTOMÁTICO DE TESTES UNITÁRIOS")
    print("   LangChain + Azure ChatGPT")
    print("=" * 70)
    print()


def check_configuration():
    """Verifica se a configuração está correta"""
    print("🔧 Verificando configuração...")
    
    provider = config.get_available_provider()
    
    if provider == "none":
        print("❌ ERRO: Nenhuma configuração de API encontrada!")
        print("\n📋 Para configurar:")
        print("1. Copie o arquivo 'config.env.example' para 'config.env'")
        print("2. Configure suas credenciais do Azure OpenAI ou OpenAI")
        print("3. Execute o script novamente")
        return False
    
    print(f"✅ Configuração encontrada: {provider.upper()}")
    return True


def demo_single_file():
    """Demonstra geração de testes para um arquivo específico"""
    print("\n📁 DEMONSTRAÇÃO: Geração de testes para arquivo específico")
    print("-" * 60)
    
    # Exemplo com calculadora
    source_file = "examples/calculator.py"
    output_file = "generated_tests/test_calculator.py"
    
    if not os.path.exists(source_file):
        print(f"❌ Arquivo não encontrado: {source_file}")
        return
    
    try:
        generator = UnitTestGenerator()
        
        print(f"📖 Lendo arquivo: {source_file}")
        test_code = generator.generate_tests_from_file(
            source_file=source_file,
            output_file=output_file,
            context="Calculadora com operações matemáticas básicas e avançadas"
        )
        
        print(f"✅ Testes gerados com sucesso!")
        print(f"💾 Salvos em: {output_file}")
        print(f"📊 Tamanho do código de teste: {len(test_code)} caracteres")
        
        # Mostra preview dos testes
        print("\n📋 Preview dos testes gerados:")
        print("-" * 40)
        lines = test_code.split('\n')[:20]  # Primeiras 20 linhas
        for i, line in enumerate(lines, 1):
            print(f"{i:2d}| {line}")
        
        if len(test_code.split('\n')) > 20:
            print("    ... (mais linhas)")
        
    except Exception as e:
        print(f"❌ Erro ao gerar testes: {str(e)}")


def demo_batch_generation():
    """Demonstra geração de testes em lote"""
    print("\n📦 DEMONSTRAÇÃO: Geração de testes em lote")
    print("-" * 60)
    
    source_directory = "examples"
    output_directory = "generated_tests"
    
    if not os.path.exists(source_directory):
        print(f"❌ Diretório não encontrado: {source_directory}")
        return
    
    try:
        generator = UnitTestGenerator()
        
        print(f"📁 Processando diretório: {source_directory}")
        results = generator.batch_generate_tests(
            source_directory=source_directory,
            output_directory=output_directory,
            file_pattern="*.py"
        )
        
        print(f"\n📊 Resultados:")
        print(f"   • Arquivos processados: {len(results)}")
        
        successful = sum(1 for result in results.values() if not result.startswith("ERRO"))
        failed = len(results) - successful
        
        print(f"   • Sucessos: {successful}")
        print(f"   • Falhas: {failed}")
        
        if failed > 0:
            print("\n❌ Falhas encontradas:")
            for file_path, result in results.items():
                if result.startswith("ERRO"):
                    print(f"   • {Path(file_path).name}: {result}")
        
    except Exception as e:
        print(f"❌ Erro na geração em lote: {str(e)}")


def demo_custom_code():
    """Demonstra geração de testes para código customizado"""
    print("\n✏️  DEMONSTRAÇÃO: Geração de testes para código customizado")
    print("-" * 60)
    
    # Código de exemplo simples
    custom_code = '''
def fibonacci(n):
    """Calcula o n-ésimo número de Fibonacci"""
    if n < 0:
        raise ValueError("n deve ser não negativo")
    if n <= 1:
        return n
    return fibonacci(n-1) + fibonacci(n-2)

def is_prime(n):
    """Verifica se um número é primo"""
    if n < 2:
        return False
    for i in range(2, int(n**0.5) + 1):
        if n % i == 0:
            return False
    return True
'''
    
    try:
        generator = UnitTestGenerator()
        
        print("📝 Código de exemplo:")
        print(custom_code.strip())
        
        test_code = generator.generate_tests(
            code=custom_code,
            context="Funções matemáticas para sequência de Fibonacci e verificação de números primos",
            output_file="generated_tests/test_custom_functions.py"
        )
        
        print("✅ Testes gerados com sucesso!")
        print("💾 Salvos em: generated_tests/test_custom_functions.py")
        
        # Mostra sugestões de cobertura
        suggestions = generator.get_test_coverage_suggestions(custom_code)
        if suggestions:
            print("\n💡 Sugestões de cobertura:")
            for suggestion in suggestions:
                print(f"   • {suggestion}")
        
    except Exception as e:
        print(f"❌ Erro ao gerar testes: {str(e)}")


def show_generated_files():
    """Mostra arquivos de teste gerados"""
    print("\n📂 ARQUIVOS DE TESTE GERADOS")
    print("-" * 60)
    
    generated_dir = Path("generated_tests")
    
    if not generated_dir.exists():
        print("❌ Diretório de testes gerados não encontrado")
        return
    
    test_files = list(generated_dir.glob("test_*.py"))
    
    if not test_files:
        print("❌ Nenhum arquivo de teste encontrado")
        return
    
    print(f"📊 Total de arquivos: {len(test_files)}")
    print()
    
    for test_file in test_files:
        size = test_file.stat().st_size
        print(f"📄 {test_file.name} ({size} bytes)")
        
        # Mostra primeiras linhas do arquivo
        try:
            with open(test_file, 'r', encoding='utf-8') as f:
                lines = f.readlines()[:5]
                for line in lines:
                    print(f"    {line.rstrip()}")
                if len(f.readlines()) > 5:
                    print("    ...")
        except Exception as e:
            print(f"    ❌ Erro ao ler arquivo: {e}")
        print()


def run_generated_tests():
    """Executa os testes gerados"""
    print("\n🧪 EXECUTANDO TESTES GERADOS")
    print("-" * 60)
    
    generated_dir = Path("generated_tests")
    
    if not generated_dir.exists():
        print("❌ Diretório de testes gerados não encontrado")
        return
    
    test_files = list(generated_dir.glob("test_*.py"))
    
    if not test_files:
        print("❌ Nenhum arquivo de teste encontrado")
        return
    
    print(f"🔍 Executando {len(test_files)} arquivo(s) de teste...")
    
    try:
        import subprocess
        
        # Executa pytest nos arquivos gerados
        cmd = ["python", "-m", "pytest", str(generated_dir), "-v", "--tb=short"]
        result = subprocess.run(cmd, capture_output=True, text=True)
        
        print("📊 Resultado da execução:")
        print(result.stdout)
        
        if result.stderr:
            print("⚠️  Avisos/Erros:")
            print(result.stderr)
        
        if result.returncode == 0:
            print("✅ Todos os testes passaram!")
        else:
            print("❌ Alguns testes falharam")
            
    except FileNotFoundError:
        print("❌ pytest não encontrado. Instale com: pip install pytest")
    except Exception as e:
        print(f"❌ Erro ao executar testes: {str(e)}")


def main():
    """Função principal"""
    print_banner()
    
    # Verifica configuração
    if not check_configuration():
        return
    
    print("🚀 Iniciando demonstrações...\n")
    
    # Demonstrações
    demo_single_file()
    demo_batch_generation()
    demo_custom_code()
    
    # Mostra arquivos gerados
    show_generated_files()
    
    # Pergunta se deve executar os testes
    print("\n" + "=" * 70)
    response = input("🧪 Deseja executar os testes gerados? (s/n): ").lower().strip()
    
    if response in ['s', 'sim', 'y', 'yes']:
        run_generated_tests()
    
    print("\n🎉 Demonstração concluída!")
    print("📚 Consulte o README.md para mais informações sobre o projeto.")


if __name__ == "__main__":
    main()
