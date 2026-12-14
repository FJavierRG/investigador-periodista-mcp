"""
Pipeline de la aplicación. Ir arreglando imports poco a poco.
"""
import logging
from investigador.services.validate_user_request import validate_user_request
from investigador.services.generate_mc_query import generate_mc_query
from investigador.services.corpus_enrichment import NewsEnricher
import pickle
from rich import print
from investigador.services.create_corpus import create_corpus
import json # DEBUG
from pathlib import Path

DATA_DIR = Path(__file__).resolve().parents[3] / "data"
"""
Archivo de pegamento temporal para probar la integración de las funciones. 
Se sustituirá por un sistema de grafos.
"""
def pipeline(user_input: str):
    logging.basicConfig(level=logging.INFO)
    logger = logging.getLogger(__name__)

    logger.info("iniciando")
    mock_corpus = True # 25 noticias con el contenido incluído
    mock_enrichment = True # Aprox 20 corpus enriquecidos

    # TODO: Atención, el mockeo está en el pipeline por defecto. Aislar llegado el momento.

    if not mock_corpus:
        busqueda = user_input
        
        validation_input = validate_user_request(busqueda)
        if validation_input['parsed'].input_validation == 'Rejected':
            logger.info("Mensaje de usuario Rejected")
            return
        logger.info("Mensaje de usuario Accepted")

        # TODO: Hay que meter aquí la llamada a basic_data para saber el lugar y el año, esos datos deben pasarse al mcquery
        # investigador/services/basic_data.py
        
        query = generate_mc_query(busqueda)
        parsed_querys = query['parsed'].querys
        logger.info(f"Querys generadas: {parsed_querys}")

        corpus = create_corpus(parsed_querys)
        if len(corpus) == 0:
            return
        
    else:# Mock de corpus para desarrollo
        with open(DATA_DIR / "ejemplo_news_complete.pkl", mode="rb") as f:
            corpus = pickle.load(f) # List[dict] con campos: contenido, date, id, medio, title, url
        logger.info("Se han cargado los datos de corpus de mock")

    if not mock_enrichment:
        enricher = NewsEnricher()
        enriched_corpus = enricher.corpus_enrichment(corpus) # Peta por modelo gratuito. Mockear resultados
    else: # Mock de corpus enriquecido para desarrollo
        with open(DATA_DIR / "mock_cartography.json", mode="rb") as f:
            enriched_corpus = json.load(f)

    print(enriched_corpus[0])

    return

