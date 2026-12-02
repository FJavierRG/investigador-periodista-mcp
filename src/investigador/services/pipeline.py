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

"""
Archivo de pegamento temporal para probar la integración de las funciones. 
Se sustituirá por un sistema de grafos.
"""
def main():
    logging.basicConfig(level=logging.INFO)
    logger = logging.getLogger(__name__)

    logger.info("iniciando")
    using_mock_news = False # Se han procesado 25 noticias y extraído a ejemplo_news_complete.pkl 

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
        mediacloud_client = MediaCloudClient()
        logger.info("MC cliente creado")

        news = mediacloud_client.get_news(parsed_querys, start_date = "2026-10-01", end_date= "2026-11-01", max_stories=25) # Fechas fijas para dev
        logger.info("busqueda realizada")
        if len(news) == 0:
            # Preparar un return en condiciones si no hay noticias
            return print("No se han encontrado noticias para la búsqueda especificada.")
        news_complete = web_search(news) # List[dict] con campos: contenido, date, id, medio, title, url
        logger.info(f"Se han encontrado {len(news_complete)} noticias con información comprobable")
        # Respuesta guardada para mock en ejemplo_news_complete.pkl

        return

    with open("ejemplo_news_complete.pkl", mode="rb") as f:
        news_complete = pickle.load(f) # List[dict] con campos: contenido, date, id, medio, title, url
    logger.info("Se han cargado los datos de news_complete de mock")

    cartographer = InfoCartography()
    news_with_analysis = cartographer.news_analysis(news_complete)

if __name__ == "__main__":
    main()