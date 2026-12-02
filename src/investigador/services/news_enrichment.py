"""
El mock completo de la noticia se ha guardado en data/mock_cartography.json.
Continuar con el mock completo
"""
from src.investigador.adapters.info_extractor import map_information
from rich import print
import json # Desarrollo cargar mockdata

class InfoCartography():

    def news_enrichment(self, news: list[dict]):
        mock_data = True
        if not mock_data:
            for new in news:
                extracted_info = map_information(noticia=new)
                extracted_info = extracted_info['parsed']
                print(extracted_info)

        print("Noticia extraída mockeada")
        print("Se va a utilizar una única noticia, con varias informaciónes, mockeadas") # Ya no, cambiar
        with open("/Users/fjrg/Developer/investigador-mcp/data/ejemplo_noticia_extract.json", mode="rb") as f:
            mocked_extracted_info = json.load(f)
        #print(mocked_extracted_info)
        news[0]['Cartography_analsis'] = mocked_extracted_info
        print(news[0])
        return news