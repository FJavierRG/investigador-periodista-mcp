"""
Interfaces con el usuario para el CLI.
"""

import logging
from investigador.services.pipeline import pipeline

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

def cli_user_input():
    user_input = input("¿Qué quiere investigar?: ")
    pipeline(user_input)

if __name__ == "__main__":
    cli_user_input()
