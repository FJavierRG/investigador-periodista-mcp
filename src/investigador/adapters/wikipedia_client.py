import wikipediaapi
from wikipediaapi import WikipediaException,WikiConnectionError,WikiHttpTimeoutError,WikiInvalidJsonError,WikiHttpError
import os
from dotenv import load_dotenv
from rich import print
import logging 

logger = logging.getLogger(__name__)

load_dotenv()
WIKI_USER = os.getenv("WIKIPEDIA_USER_")

def get_wikipedia_data(wikipedia_query: str):
    """
    Hay que adaptar a que puedan pedirse 1 o más entradas. Por ahora hardcodeado a limit=1
    """
    wiki = wikipediaapi.Wikipedia(user_agent=f"{WIKI_USER}", language="es")

    try:
        results = wiki.search(f"{wikipedia_query}", limit=1)
        if results.pages:
            for title, page in results.pages.items():
                logger.info(f"Página encontrada: {title}: {page.search_meta.wordcount} words")
                titulo = title
            
            content = wiki.page(titulo)
            summary = content.summary
    except (WikiConnectionError, WikiHttpTimeoutError, WikiInvalidJsonError) as e:
        logger.exception("Error del servicio externo WikipediaAPI")
        raise
    except WikiHttpError as e:
        error = e.status_code
        if 400 <= error < 500 and error != 429:
            logger.exception("Petición rechazada por servicio externo WikipediaAPI")
        elif error == 429:
            logger.exception("Límite de peticiones del servicio externo WikipediaAPI")
        elif 500 <= error < 600:
            logger.exception("Error del servicio externo WikipediaAPI")
        else:
            logger.exception(f"Error inesperado de servicio externo WikipediaAPI: {e}")
        raise
    
    logger.info(f"Contenido de la página: {summary[:100]}")
    return summary
