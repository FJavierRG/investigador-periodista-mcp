from media_cloud_client import MediaCloudClient
from utils.web_search import web_search
import logging
from model_calls.input_validator import validate_input
from model_calls.mc_query_generator import generate_mc_query
import pickle

"""
Archivo de pegamento temporal para probar la integración de las funciones. 
Se sustituirá por un sistema de grafos.
"""
def main():
    logging.basicConfig(level=logging.INFO)
    logger = logging.getLogger(__name__)

    print("iniciando")
    using_mock_news = True # Se han procesado 25 noticias y extraído a ejemplo_news_complete.pkl 

    if not using_mock_news: # Se evita repetir para desarrollo: validación de petición, creación de query para MC, extracción de noticias con MC, búsqueda web
        busqueda = input("¿Qué quiere investigar?: ")
        validation_input = validate_input(busqueda)

        if validation_input['parsed'].input_validation == 'Rejected':
            logger.info("Mensaje de usuario Rejected")
            return

        logger.info("Mensaje de usuario Accepted")
        query = generate_mc_query(busqueda)
        parsed_querys = query['parsed'].querys
        logger.info(f"Querys generadas: {parsed_querys}")
        mediacloud_client = MediaCloudClient()
        logger.info("MC cliente creado")

        news = mediacloud_client.get_news(parsed_querys, start_date = "2026-10-01", end_date= "2026-11-01", max_stories=25)
        print("busqueda realizada")
        if len(news) == 0:
            return print("No se han encontrado noticias para la búsqueda especificada.")

        news_complete = web_search(news) # List[dict] con campos contenido, date, id, medio, title, url
        print(f"Se han encontrado {len(news_complete)} noticias con información comprobable")
        # Respuesta guardada para mock en ejemplo_news_complete.pkl

    with open("ejemplo_news_complete.pkl", mode="rb") as f:
        news_complete = pickle.load(f)
    logger.info("Se han cargado los datos de news_complete de mock")

if __name__ == "__main__":
    main()