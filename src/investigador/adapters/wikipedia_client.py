import wikipediaapi
import os
from dotenv import load_dotenv
from rich import print
import logging 

logger = logging.getLogger(__name__)

load_dotenv()
WIKI_USER = os.getenv("WIKIPEDIA_USER_")

def get_wikipedia_data(wikipedia_query: str, limit: int):
    """
    """
    wiki = wikipediaapi.Wikipedia(user_agent=f"{WIKI_USER}", language="es")

    results = wiki.search(f"{wikipedia_query}", limit=limit
                        )
    for title, page in results.pages.items():
        logger.info(f"Página encontrada: {title}: {page.search_meta.wordcount} words")
        titulo = title

    content = wiki.page(titulo)
    summary = content.summary
    logger.info(f"Contenido de la página: {summary[:100]}")
    return summary
