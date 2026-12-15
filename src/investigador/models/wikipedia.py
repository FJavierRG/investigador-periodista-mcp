from pydantic import BaseModel, Field

class BasicData(BaseModel): 
    location: str = Field(description="Localización geográfica del hecho principal. Servirá para dirigir la investigación y acotar búsquedas futuras")
    start_year: int = Field (description="Año en la que se sitúa el hecho o empieza el hecho si abarca más de un año")
    end_year: int | None = Field(default= None, description="Año en el que termina el hecho solo si aexiste un rango relevante") 

