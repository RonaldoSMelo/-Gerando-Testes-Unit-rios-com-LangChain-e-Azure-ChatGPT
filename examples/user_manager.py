"""
Exemplo de gerenciador de usuários para demonstrar geração de testes unitários
"""
import re
from typing import List, Dict, Optional
from datetime import datetime


class User:
    """Classe para representar um usuário"""
    
    def __init__(self, username: str, email: str, age: int = None):
        """
        Inicializa um usuário
        
        Args:
            username: Nome de usuário
            email: Email do usuário
            age: Idade do usuário (opcional)
        """
        self.username = username
        self.email = email
        self.age = age
        self.created_at = datetime.now()
        self.is_active = True
    
    def __str__(self) -> str:
        return f"User(username='{self.username}', email='{self.email}')"
    
    def __repr__(self) -> str:
        return self.__str__()
    
    def to_dict(self) -> Dict:
        """Converte usuário para dicionário"""
        return {
            'username': self.username,
            'email': self.email,
            'age': self.age,
            'created_at': self.created_at.isoformat(),
            'is_active': self.is_active
        }


class UserManager:
    """Gerenciador de usuários com validações e operações CRUD"""
    
    def __init__(self):
        self.users: List[User] = []
        self._next_id = 1
    
    def _validate_email(self, email: str) -> bool:
        """
        Valida formato de email
        
        Args:
            email: Email para validar
            
        Returns:
            True se email é válido, False caso contrário
        """
        pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
        return re.match(pattern, email) is not None
    
    def _validate_username(self, username: str) -> bool:
        """
        Valida nome de usuário
        
        Args:
            username: Nome de usuário para validar
            
        Returns:
            True se username é válido, False caso contrário
        """
        if not username or len(username) < 3:
            return False
        
        # Username deve conter apenas letras, números e underscore
        pattern = r'^[a-zA-Z0-9_]+$'
        return re.match(pattern, username) is not None
    
    def _username_exists(self, username: str) -> bool:
        """
        Verifica se username já existe
        
        Args:
            username: Nome de usuário para verificar
            
        Returns:
            True se username existe, False caso contrário
        """
        return any(user.username == username for user in self.users)
    
    def _email_exists(self, email: str) -> bool:
        """
        Verifica se email já existe
        
        Args:
            email: Email para verificar
            
        Returns:
            True se email existe, False caso contrário
        """
        return any(user.email == email for user in self.users)
    
    def create_user(self, username: str, email: str, age: int = None) -> User:
        """
        Cria um novo usuário
        
        Args:
            username: Nome de usuário
            email: Email do usuário
            age: Idade do usuário (opcional)
            
        Returns:
            Usuário criado
            
        Raises:
            ValueError: Se dados são inválidos ou usuário já existe
        """
        if not self._validate_username(username):
            raise ValueError("Nome de usuário inválido. Deve ter pelo menos 3 caracteres e conter apenas letras, números e underscore.")
        
        if not self._validate_email(email):
            raise ValueError("Email inválido. Formato deve ser válido.")
        
        if self._username_exists(username):
            raise ValueError(f"Usuário '{username}' já existe.")
        
        if self._email_exists(email):
            raise ValueError(f"Email '{email}' já está em uso.")
        
        if age is not None and (age < 0 or age > 150):
            raise ValueError("Idade deve estar entre 0 e 150 anos.")
        
        user = User(username, email, age)
        self.users.append(user)
        return user
    
    def get_user_by_username(self, username: str) -> Optional[User]:
        """
        Busca usuário por nome de usuário
        
        Args:
            username: Nome de usuário para buscar
            
        Returns:
            Usuário encontrado ou None
        """
        for user in self.users:
            if user.username == username:
                return user
        return None
    
    def get_user_by_email(self, email: str) -> Optional[User]:
        """
        Busca usuário por email
        
        Args:
            email: Email para buscar
            
        Returns:
            Usuário encontrado ou None
        """
        for user in self.users:
            if user.email == email:
                return user
        return None
    
    def get_all_users(self) -> List[User]:
        """
        Retorna todos os usuários
        
        Returns:
            Lista de todos os usuários
        """
        return self.users.copy()
    
    def get_active_users(self) -> List[User]:
        """
        Retorna apenas usuários ativos
        
        Returns:
            Lista de usuários ativos
        """
        return [user for user in self.users if user.is_active]
    
    def get_users_by_age_range(self, min_age: int, max_age: int) -> List[User]:
        """
        Retorna usuários em uma faixa etária
        
        Args:
            min_age: Idade mínima
            max_age: Idade máxima
            
        Returns:
            Lista de usuários na faixa etária
            
        Raises:
            ValueError: Se faixa etária é inválida
        """
        if min_age < 0 or max_age < 0:
            raise ValueError("Idades devem ser positivas")
        
        if min_age > max_age:
            raise ValueError("Idade mínima não pode ser maior que idade máxima")
        
        return [user for user in self.users 
                if user.age is not None and min_age <= user.age <= max_age]
    
    def update_user_email(self, username: str, new_email: str) -> User:
        """
        Atualiza email de um usuário
        
        Args:
            username: Nome de usuário
            new_email: Novo email
            
        Returns:
            Usuário atualizado
            
        Raises:
            ValueError: Se dados são inválidos
        """
        user = self.get_user_by_username(username)
        if not user:
            raise ValueError(f"Usuário '{username}' não encontrado.")
        
        if not self._validate_email(new_email):
            raise ValueError("Email inválido. Formato deve ser válido.")
        
        if self._email_exists(new_email) and user.email != new_email:
            raise ValueError(f"Email '{new_email}' já está em uso.")
        
        user.email = new_email
        return user
    
    def deactivate_user(self, username: str) -> User:
        """
        Desativa um usuário
        
        Args:
            username: Nome de usuário
            
        Returns:
            Usuário desativado
            
        Raises:
            ValueError: Se usuário não existe
        """
        user = self.get_user_by_username(username)
        if not user:
            raise ValueError(f"Usuário '{username}' não encontrado.")
        
        user.is_active = False
        return user
    
    def activate_user(self, username: str) -> User:
        """
        Ativa um usuário
        
        Args:
            username: Nome de usuário
            
        Returns:
            Usuário ativado
            
        Raises:
            ValueError: Se usuário não existe
        """
        user = self.get_user_by_username(username)
        if not user:
            raise ValueError(f"Usuário '{username}' não encontrado.")
        
        user.is_active = True
        return user
    
    def delete_user(self, username: str) -> bool:
        """
        Remove um usuário
        
        Args:
            username: Nome de usuário
            
        Returns:
            True se usuário foi removido, False caso contrário
        """
        user = self.get_user_by_username(username)
        if user:
            self.users.remove(user)
            return True
        return False
    
    def get_user_count(self) -> int:
        """
        Retorna número total de usuários
        
        Returns:
            Número de usuários
        """
        return len(self.users)
    
    def get_statistics(self) -> Dict:
        """
        Retorna estatísticas dos usuários
        
        Returns:
            Dicionário com estatísticas
        """
        total_users = len(self.users)
        active_users = len(self.get_active_users())
        
        ages = [user.age for user in self.users if user.age is not None]
        avg_age = sum(ages) / len(ages) if ages else 0
        
        return {
            'total_users': total_users,
            'active_users': active_users,
            'inactive_users': total_users - active_users,
            'average_age': round(avg_age, 2),
            'users_with_age': len(ages)
        }
