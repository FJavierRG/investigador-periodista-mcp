"""
Pipeline de la aplicación. Ir arreglando imports poco a poco.
"""
import logging
from investigador.services.validate_user_request import validate_user_request
from investigador.services.generate_mc_query import generate_mc_query
from investigador.services.news_enrichment import NewsEnricher
import pickle
from rich import print
from investigador.services.create_corpus import create_corpus
import json # DEBUG
"""
Archivo de pegamento temporal para probar la integración de las funciones. 
Se sustituirá por un sistema de grafos.
"""
def pipeline(user_input: str):
    logging.basicConfig(level=logging.INFO)
    logger = logging.getLogger(__name__)

    logger.info("iniciando")
    mock_news = True # Se han procesado 25 noticias
    mock_corpus = True # Las 25 noticias con el contenido incluído
    mock_enrichment = True # Aprox 20 corpus enriquecidos

    # TODO: Atención, el mockeo está en el pipeline por defecto. Invertir llegado el momento.

    if not mock_news: # Se evita repetir para desarrollo: validación de petición, creación de query para MC, extracción de noticias con MC, búsqueda web
        busqueda = user_input
        validation_input = validate_user_request(busqueda)

        if validation_input['parsed'].input_validation == 'Rejected':
            logger.info("Mensaje de usuario Rejected")
            return

        logger.info("Mensaje de usuario Accepted")
        query = generate_mc_query(busqueda)
        parsed_querys = query['parsed'].querys
        logger.info(f"Querys generadas: {parsed_querys}")

    if not mock_corpus:
        corpus = create_corpus(parsed_querys)
        if len(corpus) == 0:
            return
        
    # Mock de corpus para desarrollo
    with open("/Users/fjrg/Developer/investigador-mcp/data/ejemplo_news_complete.pkl", mode="rb") as f:
        corpus = pickle.load(f) # List[dict] con campos: contenido, date, id, medio, title, url
    logger.info("Se han cargado los datos de corpus de mock")

    if not mock_enrichment:
        enricher = NewsEnricher()
        enriched_news = enricher.news_enrichment(corpus)
    with open("/Users/fjrg/Developer/investigador-mcp/data/mock_cartography.json", mode="rb") as f:
        enriched_news = json.load(f)

    print(enriched_news[0])

    return

