"""
Pipeline de la aplicación. Ir arreglando imports poco a poco.
"""
from src.investigador.adapters.trafilatura_client import web_search
from src.investigador.adapters.media_cloud_client import MediaCloudClient
from src.investigador.adapters.info_extractor import InfoExtractor
import logging
from src.investigador.services.validate_user_request import validate_user_request
from src.investigador.services.generate_mc_query import generate_mc_query
from src.investigador.services.news_analysis import InfoCartography
import pickle
from rich import print
from src.investigador.interfaces.cli import cli_user_input
from src.investigador.services.create_corpus import create_corpus
"""
Archivo de pegamento temporal para probar la integración de las funciones. 
Se sustituirá por un sistema de grafos.
"""
def main():
    logging.basicConfig(level=logging.INFO)
    logger = logging.getLogger(__name__)

    logger.info("iniciando")
    using_mock_news = True # Se han procesado 25 noticias y extraído a ejemplo_news_complete.pkl 

    if not using_mock_news: # Se evita repetir para desarrollo: validación de petición, creación de query para MC, extracción de noticias con MC, búsqueda web
        busqueda = cli_user_input()
        validation_input = validate_user_request(busqueda)

        if validation_input['parsed'].input_validation == 'Rejected':
            logger.info("Mensaje de usuario Rejected")
            return

        logger.info("Mensaje de usuario Accepted")
        query = generate_mc_query(busqueda)
        parsed_querys = query['parsed'].querys
        logger.info(f"Querys generadas: {parsed_querys}")
        corpus = create_corpus(parsed_querys)
        if len(corpus) == 0:
            return
        logger.info(f"Se han encontrado {len(corpus)} noticias con información comprobable")
        return

    # Mock de corpus para desarrollo
    with open("ejemplo_news_complete.pkl", mode="rb") as f:
        corpus = pickle.load(f) # List[dict] con campos: contenido, date, id, medio, title, url
    logger.info("Se han cargado los datos de corpus de mock")

    cartographer = InfoCartography()
    enriched_news = cartographer.news_enrichment(corpus)

if __name__ == "__main__":
    main()