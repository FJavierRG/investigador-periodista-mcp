# Investigador

Aplicación que recibe una afirmación humana sobre un hecho, investiga cómo ha sido representada en los medios y devuelve un documento con la cartografía informativa de esa afirmación.

La cartografía no determina qué es verdad ni detecta bulos. Recoge lo que se ha dicho en los medios, quién ha dicho qué, qué grupos de opinión hay en torno a una información y qué contradicciones existen.

## Estado

Proyecto en desarrollo temprano (estimación: en torno al 30 % implementado). La arquitectura y las interfaces cambiarán.

Implementado:
- Validación de la afirmación del usuario.
- Cliente de Media Cloud con reintentos y control de límite de peticiones.
- Extracción del contenido de las noticias.
- Extracción estructurada de afirmaciones por noticia (fuente, tipo de atribución, certeza, entidades).
- Consulta del corpus enriquecido sobre SQLite.
- Grafo principal: validación y entrada a CorpusGraph.
- CorpusGraph: primera versión del subgrafo de datos básicos (país y rango de años del acontecimiento, vía Wikipedia).

Pendiente: el resto de CorpusGraph, ResearchGraph, el procesamiento concurrente, la persistencia y los criterios de finalización de los agentes.

## Arquitectura

Arquitectura híbrida que combina procesos deterministas con agentes autónomos, organizada con LangGraph en un grafo principal y dos subgrafos. Entre ambos subgrafos hay un corpus enriquecido que existe como entidad de datos independiente y reutilizable.

- `CorpusGraph`: responsabilidad documental. Construye el material de investigación.
- `ResearchGraph`: responsabilidad analítica. Investiga ese material y redacta la cartografía.

### Grafo principal

Orquesta el proceso completo sin conocer el detalle interno de cada subgrafo. El estado lleva la afirmación y referencias al corpus y a la cartografía, no los textos.

```mermaid
flowchart LR
    S([START]) --> V[Validar afirmación]
    V -->|válida| C[CorpusGraph]
    V -->|inválida| E1([END])
    C --> R[ResearchGraph]
    R --> E2([END])
```

### CorpusGraph

Un agente localiza el acontecimiento (país y rango de años) con Wikipedia y deja esos datos en el estado del corpus. Otro construye y reformula consultas a Media Cloud. Mientras recupera URLs, un pipeline concurrente extrae y enriquece las noticias.

```mermaid
flowchart TD
    S([START]) --> B[Datos básicos]
    B <--> W[ToolNode]
    W -.- HW["Wikipedia<br/>país y rango de años"]
    B --> A[Agente de recuperación]
    A <--> T[ToolNode]
    T -.- H["Consultas a Media Cloud"]
    A -->|batches de URLs| Q[Cola de procesamiento]
    Q --> X[Extracción con Trafilatura]
    X --> N1[Análisis semántico]
    X --> N2[Análisis del discurso]
    X --> N3[Análisis de entidades]
    X --> N4[Análisis de certeza]
    N1 --> Y[Sincronización]
    N2 --> Y
    N3 --> Y
    N4 --> Y
    A -->|búsqueda completada| Y
    Y --> C[Corpus enriquecido]
    C --> E([END])
```

### ResearchGraph

Proceso principalmente agéntico (patrón ReAct): el agente decide qué investigar en función de los resultados de sus consultas anteriores.

```mermaid
flowchart TD
    S([START]) --> A[Agente investigador]
    A --> D{tools_condition}
    D -->|usa herramientas| T[ToolNode]
    T --> A
    D -->|finalizar| E([END])
    T -.- H["Consultar corpus<br/>Detectar contradicciones<br/>Analizar grupos de opinión<br/>Investigar narrativas<br/>Comparar perspectivas"]
```

## Decisiones abiertas

- Tecnología de almacenamiento de los corpus y sus enriquecimientos.
- Implementación del procesamiento concurrente.
- Criterios de suficiencia, diversidad y representatividad del corpus.
- Criterios de finalización del agente investigador.
- Persistencia, checkpoints y recuperación ante fallos.

Está previsto servir el sistema como aplicación y exponer algunas de sus herramientas internas como servidores MCP independientes.

## Estructura

```
src/investigador/
    adapters/       clientes de servicios externos y factoría de LLMs
    graphs/         un paquete por grafo, cada uno con su definición y sus nodos
        main/
            graph.py              grafo principal
            nodes.py              validación de la afirmación
        corpus/
            main_graph.py         CorpusGraph
            basic_data_graph.py   subgrafo de datos básicos
            nodes.py              agente de datos básicos
    interfaces/     CLI
    models/         estados del grafo y esquemas de datos
    prompts/        prompts del sistema
    services/       lógica de cada etapa
    tools/          herramientas de los agentes (Wikipedia)
tests/
```
