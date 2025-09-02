"""
Exemplo de calculadora simples para demonstrar geração de testes unitários
"""
import math
from typing import Union


class Calculator:
    """Classe para operações matemáticas básicas"""
    
    def __init__(self):
        self.history = []
    
    def add(self, a: Union[int, float], b: Union[int, float]) -> Union[int, float]:
        """
        Soma dois números
        
        Args:
            a: Primeiro número
            b: Segundo número
            
        Returns:
            Soma dos números
        """
        result = a + b
        self.history.append(f"{a} + {b} = {result}")
        return result
    
    def subtract(self, a: Union[int, float], b: Union[int, float]) -> Union[int, float]:
        """
        Subtrai dois números
        
        Args:
            a: Primeiro número
            b: Segundo número
            
        Returns:
            Diferença dos números
        """
        result = a - b
        self.history.append(f"{a} - {b} = {result}")
        return result
    
    def multiply(self, a: Union[int, float], b: Union[int, float]) -> Union[int, float]:
        """
        Multiplica dois números
        
        Args:
            a: Primeiro número
            b: Segundo número
            
        Returns:
            Produto dos números
        """
        result = a * b
        self.history.append(f"{a} * {b} = {result}")
        return result
    
    def divide(self, a: Union[int, float], b: Union[int, float]) -> Union[int, float]:
        """
        Divide dois números
        
        Args:
            a: Dividendo
            b: Divisor
            
        Returns:
            Quociente dos números
            
        Raises:
            ValueError: Se o divisor for zero
        """
        if b == 0:
            raise ValueError("Divisão por zero não é permitida")
        
        result = a / b
        self.history.append(f"{a} / {b} = {result}")
        return result
    
    def power(self, base: Union[int, float], exponent: Union[int, float]) -> Union[int, float]:
        """
        Calcula potência
        
        Args:
            base: Base
            exponent: Expoente
            
        Returns:
            Resultado da potência
        """
        result = math.pow(base, exponent)
        self.history.append(f"{base} ^ {exponent} = {result}")
        return result
    
    def square_root(self, number: Union[int, float]) -> float:
        """
        Calcula raiz quadrada
        
        Args:
            number: Número para calcular a raiz
            
        Returns:
            Raiz quadrada do número
            
        Raises:
            ValueError: Se o número for negativo
        """
        if number < 0:
            raise ValueError("Raiz quadrada de número negativo não é permitida")
        
        result = math.sqrt(number)
        self.history.append(f"√{number} = {result}")
        return result
    
    def get_history(self) -> list:
        """
        Retorna o histórico de operações
        
        Returns:
            Lista com histórico de operações
        """
        return self.history.copy()
    
    def clear_history(self):
        """Limpa o histórico de operações"""
        self.history.clear()
    
    def get_last_operation(self) -> str:
        """
        Retorna a última operação realizada
        
        Returns:
            String com a última operação
            
        Raises:
            IndexError: Se não houver operações no histórico
        """
        if not self.history:
            raise IndexError("Nenhuma operação no histórico")
        
        return self.history[-1]


class AdvancedCalculator(Calculator):
    """Calculadora avançada com operações adicionais"""
    
    def factorial(self, n: int) -> int:
        """
        Calcula fatorial de um número
        
        Args:
            n: Número para calcular fatorial
            
        Returns:
            Fatorial do número
            
        Raises:
            ValueError: Se o número for negativo
        """
        if n < 0:
            raise ValueError("Fatorial de número negativo não é permitido")
        
        if n == 0 or n == 1:
            result = 1
        else:
            result = math.factorial(n)
        
        self.history.append(f"{n}! = {result}")
        return result
    
    def percentage(self, value: Union[int, float], percentage: Union[int, float]) -> Union[int, float]:
        """
        Calcula porcentagem de um valor
        
        Args:
            value: Valor base
            percentage: Porcentagem (0-100)
            
        Returns:
            Valor da porcentagem
        """
        result = (value * percentage) / 100
        self.history.append(f"{percentage}% de {value} = {result}")
        return result
    
    def compound_interest(self, principal: Union[int, float], 
                         rate: Union[int, float], 
                         time: int) -> float:
        """
        Calcula juros compostos
        
        Args:
            principal: Valor principal
            rate: Taxa de juros (em decimal, ex: 0.05 para 5%)
            time: Tempo em anos
            
        Returns:
            Valor final com juros compostos
        """
        result = principal * math.pow(1 + rate, time)
        self.history.append(f"Juros compostos: {principal} * (1 + {rate})^{time} = {result}")
        return result
