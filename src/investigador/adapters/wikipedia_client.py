import wikipediaapi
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

    results = wiki.search(f"{wikipedia_query}", limit=1
                        )
    for title, page in results.pages.items():
        logger.info(f"Página encontrada: {title}: {page.search_meta.wordcount} words")
        titulo = title
    if not title:
        return "No se ha podido extraer artículo de Wikipedia"
    content = wiki.page(titulo)
    summary = content.summary
    logger.info(f"Contenido de la página: {summary[:100]}")
    return summary
