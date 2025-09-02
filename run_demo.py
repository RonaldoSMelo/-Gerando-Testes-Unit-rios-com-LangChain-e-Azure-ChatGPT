#!/usr/bin/env python3
"""
Script simplificado para executar a demonstração
"""
import sys
import os
from pathlib import Path

# Adiciona o diretório atual ao path
sys.path.insert(0, str(Path(__file__).parent))

# Importa e executa a demonstração
from demo import main

if __name__ == "__main__":
    main()
