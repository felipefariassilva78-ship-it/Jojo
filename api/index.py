import sys
import os

# Adiciona a raiz do projeto ao Python path para importar o app
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from app import app