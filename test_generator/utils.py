"""
Utilitários para análise e processamento de código Python
"""
import ast
import re
from typing import List, Dict, Set, Tuple
from pathlib import Path


class CodeAnalyzer:
    """Analisador de código Python para extrair informações úteis para geração de testes"""
    
    def __init__(self):
        self.functions = []
        self.classes = []
        self.imports = []
        self.exceptions = []
    
    def analyze_file(self, file_path: str) -> Dict:
        """
        Analisa um arquivo Python e extrai informações
        
        Args:
            file_path: Caminho para o arquivo Python
            
        Returns:
            Dicionário com informações extraídas
        """
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                content = f.read()
            
            return self.analyze_code(content)
            
        except Exception as e:
            return {"error": str(e)}
    
    def analyze_code(self, code: str) -> Dict:
        """
        Analisa código Python e extrai informações
        
        Args:
            code: Código Python como string
            
        Returns:
            Dicionário com informações extraídas
        """
        try:
            tree = ast.parse(code)
            
            analysis = {
                "functions": self._extract_functions(tree),
                "classes": self._extract_classes(tree),
                "imports": self._extract_imports(tree),
                "exceptions": self._extract_exceptions(tree),
                "complexity": self._calculate_complexity(tree),
                "suggestions": []
            }
            
            # Gera sugestões baseadas na análise
            analysis["suggestions"] = self._generate_suggestions(analysis)
            
            return analysis
            
        except SyntaxError as e:
            return {"error": f"Erro de sintaxe: {str(e)}"}
        except Exception as e:
            return {"error": f"Erro na análise: {str(e)}"}
    
    def _extract_functions(self, tree: ast.AST) -> List[Dict]:
        """Extrai informações sobre funções"""
        functions = []
        
        for node in ast.walk(tree):
            if isinstance(node, ast.FunctionDef):
                func_info = {
                    "name": node.name,
                    "line": node.lineno,
                    "args": [arg.arg for arg in node.args.args],
                    "returns": self._get_return_type(node),
                    "docstring": ast.get_docstring(node),
                    "is_public": not node.name.startswith('_'),
                    "complexity": self._calculate_function_complexity(node)
                }
                functions.append(func_info)
        
        return functions
    
    def _extract_classes(self, tree: ast.AST) -> List[Dict]:
        """Extrai informações sobre classes"""
        classes = []
        
        for node in ast.walk(tree):
            if isinstance(node, ast.ClassDef):
                class_info = {
                    "name": node.name,
                    "line": node.lineno,
                    "methods": [],
                    "docstring": ast.get_docstring(node),
                    "inheritance": [base.id for base in node.bases if isinstance(base, ast.Name)]
                }
                
                # Extrai métodos da classe
                for item in node.body:
                    if isinstance(item, ast.FunctionDef):
                        method_info = {
                            "name": item.name,
                            "line": item.lineno,
                            "args": [arg.arg for arg in item.args.args],
                            "is_public": not item.name.startswith('_'),
                            "is_init": item.name == "__init__"
                        }
                        class_info["methods"].append(method_info)
                
                classes.append(class_info)
        
        return classes
    
    def _extract_imports(self, tree: ast.AST) -> List[Dict]:
        """Extrai informações sobre imports"""
        imports = []
        
        for node in ast.walk(tree):
            if isinstance(node, ast.Import):
                for alias in node.names:
                    imports.append({
                        "type": "import",
                        "module": alias.name,
                        "alias": alias.asname,
                        "line": node.lineno
                    })
            elif isinstance(node, ast.ImportFrom):
                for alias in node.names:
                    imports.append({
                        "type": "from_import",
                        "module": node.module,
                        "name": alias.name,
                        "alias": alias.asname,
                        "line": node.lineno
                    })
        
        return imports
    
    def _extract_exceptions(self, tree: ast.AST) -> List[Dict]:
        """Extrai informações sobre tratamento de exceções"""
        exceptions = []
        
        for node in ast.walk(tree):
            if isinstance(node, ast.Raise):
                exc_info = {
                    "type": "raise",
                    "line": node.lineno,
                    "exception": self._get_exception_name(node.exc)
                }
                exceptions.append(exc_info)
            elif isinstance(node, ast.Try):
                for handler in node.handlers:
                    exc_info = {
                        "type": "except",
                        "line": handler.lineno,
                        "exception": self._get_exception_name(handler.type)
                    }
                    exceptions.append(exc_info)
        
        return exceptions
    
    def _get_exception_name(self, exc_node) -> str:
        """Extrai nome da exceção"""
        if exc_node is None:
            return "Exception"
        
        if isinstance(exc_node, ast.Name):
            return exc_node.id
        elif isinstance(exc_node, ast.Attribute):
            return f"{exc_node.value.id}.{exc_node.attr}"
        else:
            return "Exception"
    
    def _get_return_type(self, func_node: ast.FunctionDef) -> str:
        """Extrai tipo de retorno da função"""
        if func_node.returns:
            if isinstance(func_node.returns, ast.Name):
                return func_node.returns.id
            elif isinstance(func_node.returns, ast.Attribute):
                return f"{func_node.returns.value.id}.{func_node.returns.attr}"
        return "Any"
    
    def _calculate_complexity(self, tree: ast.AST) -> int:
        """Calcula complexidade ciclomática do código"""
        complexity = 1  # Base complexity
        
        for node in ast.walk(tree):
            if isinstance(node, (ast.If, ast.While, ast.For, ast.AsyncFor)):
                complexity += 1
            elif isinstance(node, ast.ExceptHandler):
                complexity += 1
            elif isinstance(node, ast.BoolOp):
                complexity += len(node.values) - 1
        
        return complexity
    
    def _calculate_function_complexity(self, func_node: ast.FunctionDef) -> int:
        """Calcula complexidade de uma função específica"""
        complexity = 1
        
        for node in ast.walk(func_node):
            if isinstance(node, (ast.If, ast.While, ast.For, ast.AsyncFor)):
                complexity += 1
            elif isinstance(node, ast.ExceptHandler):
                complexity += 1
            elif isinstance(node, ast.BoolOp):
                complexity += len(node.values) - 1
        
        return complexity
    
    def _generate_suggestions(self, analysis: Dict) -> List[str]:
        """Gera sugestões baseadas na análise do código"""
        suggestions = []
        
        # Sugestões baseadas em funções
        functions = analysis.get("functions", [])
        if functions:
            public_functions = [f for f in functions if f["is_public"]]
            if public_functions:
                suggestions.append(f"Teste todas as {len(public_functions)} funções públicas")
            
            complex_functions = [f for f in functions if f["complexity"] > 5]
            if complex_functions:
                suggestions.append(f"Funções complexas encontradas: {[f['name'] for f in complex_functions]}")
        
        # Sugestões baseadas em classes
        classes = analysis.get("classes", [])
        if classes:
            for cls in classes:
                public_methods = [m for m in cls["methods"] if m["is_public"]]
                if public_methods:
                    suggestions.append(f"Teste métodos públicos da classe {cls['name']}")
        
        # Sugestões baseadas em exceções
        exceptions = analysis.get("exceptions", [])
        if exceptions:
            suggestions.append("Teste cenários de exceção e tratamento de erros")
        
        # Sugestões baseadas em complexidade
        complexity = analysis.get("complexity", 0)
        if complexity > 10:
            suggestions.append("Código com alta complexidade - considere refatoração")
        
        return suggestions


def format_analysis_report(analysis: Dict) -> str:
    """
    Formata relatório de análise em texto legível
    
    Args:
        analysis: Dicionário com análise do código
        
    Returns:
        Relatório formatado
    """
    if "error" in analysis:
        return f"❌ Erro na análise: {analysis['error']}"
    
    report = []
    report.append("📊 RELATÓRIO DE ANÁLISE DE CÓDIGO")
    report.append("=" * 50)
    
    # Funções
    functions = analysis.get("functions", [])
    if functions:
        report.append(f"\n🔧 FUNÇÕES ({len(functions)}):")
        for func in functions:
            visibility = "público" if func["is_public"] else "privado"
            report.append(f"  • {func['name']} (linha {func['line']}) - {visibility}")
            if func["complexity"] > 5:
                report.append(f"    ⚠️  Complexidade alta: {func['complexity']}")
    
    # Classes
    classes = analysis.get("classes", [])
    if classes:
        report.append(f"\n🏗️  CLASSES ({len(classes)}):")
        for cls in classes:
            report.append(f"  • {cls['name']} (linha {cls['line']})")
            if cls["methods"]:
                public_methods = [m for m in cls["methods"] if m["is_public"]]
                report.append(f"    Métodos públicos: {len(public_methods)}")
    
    # Imports
    imports = analysis.get("imports", [])
    if imports:
        report.append(f"\n📦 IMPORTS ({len(imports)}):")
        for imp in imports[:10]:  # Mostra apenas os primeiros 10
            if imp["type"] == "import":
                report.append(f"  • import {imp['module']}")
            else:
                report.append(f"  • from {imp['module']} import {imp['name']}")
        
        if len(imports) > 10:
            report.append(f"  ... e mais {len(imports) - 10} imports")
    
    # Exceções
    exceptions = analysis.get("exceptions", [])
    if exceptions:
        report.append(f"\n⚠️  EXCEÇÕES ({len(exceptions)}):")
        for exc in exceptions:
            report.append(f"  • {exc['type']}: {exc['exception']} (linha {exc['line']})")
    
    # Complexidade
    complexity = analysis.get("complexity", 0)
    report.append(f"\n📈 COMPLEXIDADE CICLOMÁTICA: {complexity}")
    if complexity > 10:
        report.append("  ⚠️  Complexidade alta - considere refatoração")
    
    # Sugestões
    suggestions = analysis.get("suggestions", [])
    if suggestions:
        report.append(f"\n💡 SUGESTÕES:")
        for suggestion in suggestions:
            report.append(f"  • {suggestion}")
    
    return "\n".join(report)


def get_test_file_name(source_file: str) -> str:
    """
    Gera nome do arquivo de teste baseado no arquivo fonte
    
    Args:
        source_file: Caminho do arquivo fonte
        
    Returns:
        Nome do arquivo de teste
    """
    source_path = Path(source_file)
    return f"test_{source_path.stem}.py"


def validate_test_code(test_code: str) -> Dict:
    """
    Valida se o código de teste gerado é válido
    
    Args:
        test_code: Código de teste como string
        
    Returns:
        Dicionário com resultado da validação
    """
    try:
        # Tenta fazer parse do código
        ast.parse(test_code)
        
        # Verifica se contém elementos essenciais
        tree = ast.parse(test_code)
        
        has_imports = any(isinstance(node, (ast.Import, ast.ImportFrom)) for node in ast.walk(tree))
        has_test_functions = any(
            isinstance(node, ast.FunctionDef) and node.name.startswith('test_')
            for node in ast.walk(tree)
        )
        has_assertions = any(
            isinstance(node, ast.Assert) for node in ast.walk(tree)
        )
        
        return {
            "valid": True,
            "has_imports": has_imports,
            "has_test_functions": has_test_functions,
            "has_assertions": has_assertions,
            "syntax_valid": True
        }
        
    except SyntaxError as e:
        return {
            "valid": False,
            "error": f"Erro de sintaxe: {str(e)}",
            "syntax_valid": False
        }
    except Exception as e:
        return {
            "valid": False,
            "error": f"Erro na validação: {str(e)}",
            "syntax_valid": False
        }
