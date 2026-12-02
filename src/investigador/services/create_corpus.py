"""
Aquí va toda la comunicación con la API de Media Cloud y la API de Trafilatura.
"""
from src.investigador.adapters.media_cloud_client import MediaCloudClient
from src.investigador.adapters.trafilatura_client import web_search
import logging

logger = logging.getLogger(__name__)

def create_corpus(parsed_querys: list[str])-> list[dict]:
    """
    Crea un corpus de noticias.
    """
    logger.info("iniciando creación de corpus")

    mediacloud_client = MediaCloudClient()

    logger.info("MC cliente creado")

    news = mediacloud_client.get_news(parsed_querys, start_date = "2026-10-01", end_date= "2026-11-01", max_stories=25) # Fechas fijas para dev
    logger.info("busqueda realizada")
    if len(news) == 0:
        # Preparar un return en condiciones si no hay noticias
        logger.warning("No se han encontrado noticias para la búsqueda especificada.")
        return []
    news_complete = web_search(news) # List[dict] con campos: contenido, date, id, medio, title, url
    logger.info(f"Se han encontrado {len(news_complete)} noticias con información comprobable")

    return news_complete