from investigador.adapters.wikipedia_client import get_wikipedia_data
from langchain_core.tools import tool

@tool
def pget_basic_data(wikipedia_query: str, limit: int)->str:
    """
    Busca artículos de Wikipedia mediante el motor de búsqueda CirrusSearch
    de MediaWiki.

    Utiliza esta herramienta para localizar artículos relacionados con
    acontecimientos, personas, lugares, conceptos o entidades cuyo contenido
    sea necesario consultar.

    ## Parámetros

    wikipedia_query (str): Consulta de búsqueda utilizando términos clave y,
    opcionalmente, operadores de CirrusSearch. La cadena se transmite
    directamente al parámetro srsearch de la API de MediaWiki.
    limit (int): límite de resultados, empezar con 1.

    ## Sintaxis de búsqueda

    - `guerra civil española`: búsqueda por términos.
    - `"guerra civil española"`: búsqueda de una frase exacta.
    - `intitle:"guerra civil"`: búsqueda de una frase en el título.
    - `guerra -mundial`: exclusión de términos.
    - `guerra OR batalla`: búsqueda de términos alternativos.
    - `comput*`: búsqueda mediante comodines.
    - `Einsten~`: búsqueda tolerante a errores ortográficos.

    ## Directrices de uso

    - Formula consultas breves con los términos más representativos
    de la entidad o acontecimiento buscado.
    - Prioriza nombres propios, denominaciones oficiales y términos
    distintivos frente a preguntas en lenguaje natural.
    - Evita añadir información innecesaria o datos no confirmados.
    - Comienza con búsquedas simples y utiliza operadores avanzados
    cuando sea necesario restringir o desambiguar los resultados.
    - Si los resultados no son relevantes, reformula la consulta
    utilizando menos términos, sinónimos o nombres alternativos.

    ## Características del motor de búsqueda

    - La búsqueda es principalmente léxica, no semántica.
    - No distingue entre mayúsculas y minúsculas.
    - Aplica procesamiento lingüístico según el idioma.
    - Busca tanto en los títulos como en el contenido.
    - Los términos no tienen que aparecer consecutivamente, salvo
    cuando se utilizan comillas.
    - Añadir demasiados términos puede restringir los resultados.

    ## Retorno

    Lista de títulos de artículos de Wikipedia ordenados por relevancia,
    sin puntuaciones de similitud.

    La herramienta no devuelve el contenido de los artículos ni verifica
    que los resultados correspondan exactamente a la entidad buscada.
    """
    wiki_info = get_wikipedia_data(wikipedia_query, limit)
    return wiki_info
