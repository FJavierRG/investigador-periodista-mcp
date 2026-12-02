"""
Media Cloud utiliza búsquedas léxicas con operadores booleanos, no búsquedas semánticas en lenguaje natural
La sintaxis que admite Media Cloud es la siguiente:

AND	Exige ambos términos.
OR	Exige al menos uno.
NOT	Excluye un término.
"etexto"	Busca una expresión exacta.
text*	Busca distintas terminaciones.
(A OR B)	Agrupa condiciones.
"texto"~5	Busca términos próximos entre sí.
article_title:Texto	Busca únicamente en titulares.
language:es	Restringe el idioma al español.

"""

import mediacloud.api
from dotenv import load_dotenv
import os
from datetime import datetime as dt
import time
import random
import logging
import hashlib
from mediacloud.error import APIResponseError
from requests.exceptions import ReadTimeout

load_dotenv() 

MEDIACLOUD_API_KEY = os.getenv("MEDIACLOUD_API_KEY")
logger = logging.getLogger(__name__)

class MediaCloudClient:
    def __init__(self):
        self.api_key = MEDIACLOUD_API_KEY
        self.client_search = mediacloud.api.SearchApi(self.api_key)
        self.client_directory = mediacloud.api.DirectoryApi(self.api_key)
        self.sources = [34412356, 38002034] # 2 principales colecciones de medios españoles de media cloud
        self.page_size = 25

    @staticmethod
    def _create_id_hash(url: str)-> str:
        return hashlib.sha256(url.encode("utf-8")).hexdigest()[:16]

    def _get_raw_news(self, query: str, start_date: str, end_date: str, max_stories: int)-> list[dict]:
            
            """
            Obtiene noticias de Media Cloud.

            Args:
                query: Query de Media Cloud.
                start_date: Fecha de inicio.
                end_date: Fecha de fin.
                max_stories: Número máximo de noticias a extraer.
            Returns:
                Lista de noticias. 
            """
            
            start_date = dt.fromisoformat(start_date).date()
            end_date = dt.fromisoformat(end_date).date()
            if start_date > end_date:
                logger.error(f"La fecha de inicio es posterior a la fecha de fin")
                raise ValueError("La fecha de inicio es posterior a la fecha de fin")

            pages = []
            more_pages = True
            pagination_token = None
            inicio = time.perf_counter()
            max_retries = 4

            while more_pages and len(pages)<max_stories:
                for i in range(max_retries):
                    try:
                        page, pagination_token = self.client_search.story_list(query, start_date, end_date,
                                                                        collection_ids=self.sources,
                                                                        pagination_token=pagination_token,
                                                                        page_size=self.page_size
                                                                        )
                        pages += page
                        logger.info("pagina extraída con éxito")
                        if pagination_token is not None:
                            more_pages = True
                        else:
                            more_pages = False
                        break
                    except ReadTimeout as e:
                        if i+1 == max_retries:
                            logger.error(f"ReadTimeout. Maximo numero de intentos alcanzados")
                            raise
                        logger.error(f"ReadTimeout, reintentando {i+1}/{max_retries}")
                        delay = i + random.uniform(0,1)
                        time.sleep(delay)
                        continue
                    except APIResponseError as e:
                        if e.response.status_code == 429:
                            if i+1 == max_retries:
                                logger.error(f"Maximo numero de intentos alcanzados")
                                raise
                            logger.error(f"RateLimit alcanzando, reintentando {i+1}/{max_retries}")
                            delay = 2 ** i + random.uniform(0,1)
                            time.sleep(delay)
                            continue
                        logger.error(f"Error al obtener contenido de MediaCloud: {e}")
                        raise

            logger.info("Todas las paginas han sido procesadas")
            if not pages:
                logger.warning(f"No se encontraron resultados para la búsqueda: {query} Para el periodo de {start_date} hasta {end_date}")
                return []
            
            fin = time.perf_counter()
            logger.info(f"Tiempo de ejecución: {fin - inicio:.2f} segundos")
            return pages

    def _structure_news_output(self, pages: list[dict])-> list[dict]:
        """
        Estructura la salida de las noticias de Media Cloud.
        """
        return [{
            "id": self._create_id_hash(pagina['url']),
            "url": pagina['url'],
            "medio": pagina['media_name'],
            "title": pagina['title'],
            "date": pagina['publish_date']
        }for pagina in pages]

    def get_news(self, query: str, start_date: str, end_date: str, max_stories: int)-> list[dict]:
        """
        Obtiene noticias de Media Cloud.
        """
        pages = self._get_raw_news(query, start_date, end_date, max_stories)
        return self._structure_news_output(pages)


def main():
    mc_client = MediaCloudClient()
    query = 'article_title:"Urda" AND accidente', '"Urda" AND (accidente OR colisión)', '"Urda" AND accidente AND (vehículo OR tráfico)'
    noticias = mc_client.get_news(query=query)
    print(noticias)

if __name__ == '__main__':
    main()