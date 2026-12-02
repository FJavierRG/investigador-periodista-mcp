"""
Interfaces con el usuario para el CLI.
"""

import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

def cli_user_input():
    return input("¿Qué quiere investigar?: ")
