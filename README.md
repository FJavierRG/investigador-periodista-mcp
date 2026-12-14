# Investigador

Sistema de investigación periodística asistido por IA. A partir de un tema o acontecimiento, reúne lo que han publicado los medios y lo contrasta con fuentes especializadas (legales, científicas, técnicas), y lo presenta de forma estructurada.

El informe final no determina qué es verdad ni detecta bulos. Recoge, por un lado, lo que se ha dicho en los medios, quién ha dicho qué, qué grupos de opinión hay entorno a una información, qué contradicciones... y, por otro, lo que dicen las fuentes oficiales o especializadas.

## Estado

Proyecto en desarrollo temprano (estimación: en torno al 25 % implementado). La arquitectura y las interfaces cambiarán.

## Flujo previsto

```mermaid
flowchart TD
    A[Consulta del usuario] --> B[Validación de la petición]
    B --> C[Contexto básico: lugar, fechas, agentes]
    C --> D[Corpus de noticias]
    D --> E[Extracción de afirmaciones por noticia]
    E --> F[Cartografía de la información]
    F --> G[Identificación de hipótesis a contrastar]
    G --> H[Investigación especializada iterativa]
    H --> I[Síntesis]
    F --> J[Informe final]
    I --> J

    classDef done fill:#dbeafe,stroke:#1e40af,color:#000
    classDef wip fill:#fef3c7,stroke:#92400e,color:#000
    classDef todo fill:#f3f4f6,stroke:#6b7280,color:#000,stroke-dasharray: 4 3

    class B,D,E done
    class C,F wip
    class G,H,I,J todo
```

Azul: implementado. Amarillo: en curso. Gris discontinuo: pendiente.

Pasos de la cartografía: situar el suceso en tiempo y lugar, identificar a los agentes con voz, agrupar posturas y sus contradicciones, y analizar el trato mediático.

## Arquitectura

- Orquestación del flujo con LangGraph (esbozo inicial del grafo principal).
- Capa de adaptadores para servicios externos: Media Cloud, extracción de contenido web con Trafilatura, Wikipedia y modelos de lenguaje vía Groq.
- Modelos Pydantic para las afirmaciones extraídas (fuente, tipo de atribución, grado de certeza, entidades).
- Consulta del corpus enriquecido mediante SQLite. 

Está previsto servir el sistema como aplicación y exponer algunas de sus herramientas internas como servidores MCP independientes.

```
src/investigador/
    adapters/     clientes de servicios externos y factoría de LLMs
    graphs/       grafo de orquestación
    interfaces/   CLI
    models/       estados del grafo y esquemas de datos
    prompts/      prompts del sistema
    services/     lógica de cada etapa
tests/

```
