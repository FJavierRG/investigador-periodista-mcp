"""
Interfaz de consulta para analizar los resultados del corpus enriquecido: poder listar, agrupar, ordenar.

Esquema (SQLite):

    noticias (1) ──< afirmaciones (1) ──< afirmacion_entidades

- noticias: una fila por artículo. `id` es el hash de la url generado al crear el corpus.
- afirmaciones: una fila por afirmación extraída de una noticia.
- afirmacion_entidades: tabla puente, una fila por par (afirmación, entidad).
"""

import json
import sqlite3
from pathlib import Path

SCHEMA = """
CREATE TABLE IF NOT EXISTS noticias (
    id          TEXT PRIMARY KEY,
    url         TEXT NOT NULL,
    medio       TEXT,
    title       TEXT,
    date        TEXT,
    contenido   TEXT
);

CREATE TABLE IF NOT EXISTS afirmaciones (
    id              INTEGER PRIMARY KEY AUTOINCREMENT,
    noticia_id      TEXT NOT NULL REFERENCES noticias(id) ON DELETE CASCADE,
    afirmacion      TEXT NOT NULL,
    fuente          TEXT,
    tipo_atribucion TEXT,
    certeza         TEXT
);

CREATE TABLE IF NOT EXISTS afirmacion_entidades (
    afirmacion_id INTEGER NOT NULL REFERENCES afirmaciones(id) ON DELETE CASCADE,
    entidad       TEXT NOT NULL,
    tipo          TEXT CHECK (tipo IN ('persona', 'organizacion', 'cargo', 'colectivo')),
    PRIMARY KEY (afirmacion_id, entidad)
);
"""


def get_connection(db_path: str | Path = ":memory:") -> sqlite3.Connection:
    """Abre una conexión con filas accesibles por nombre y claves foráneas activas."""
    conn = sqlite3.connect(db_path)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA foreign_keys = ON")
    return conn


def create_tables(conn: sqlite3.Connection) -> None:
    conn.executescript(SCHEMA)
    conn.commit()


def load_corpus_table(conn: sqlite3.Connection, corpus: list[dict]) -> dict:
    """
    Puebla las tablas a partir del corpus enriquecido (lista de dicts).

    - Crea las tablas si no existen.
    - Es idempotente por `id`: si la noticia ya existe, se actualizan sus datos
      y se reemplazan sus afirmaciones (útil al reenriquecer).
    - Lanza ValueError si alguna noticia no trae `id` o `url`.
    - Todo se hace en una sola transacción: si algo falla, no se guarda nada.

    Devuelve un resumen con los conteos insertados.
    """
    create_tables(conn)
    n_noticias = n_afirmaciones = n_entidades = 0

    with conn:  # commit al salir, rollback si hay excepción
        for noticia in corpus:
            noticia_id = noticia.get("id")
            url = noticia.get("url")
            if not noticia_id or not url:
                raise ValueError(f"Noticia sin id o url: {noticia.get('title')!r}")

            conn.execute(
                """
                INSERT INTO noticias (id, url, medio, title, date, contenido)
                VALUES (?, ?, ?, ?, ?, ?)
                ON CONFLICT(id) DO UPDATE SET
                    url         = excluded.url,
                    medio       = excluded.medio,
                    title       = excluded.title,
                    date        = excluded.date,
                    contenido   = COALESCE(excluded.contenido, noticias.contenido)
                """,
                (
                    noticia_id,
                    url,
                    noticia.get("medio"),
                    noticia.get("title"),
                    noticia.get("date"),
                    noticia.get("contenido"),
                ),
            )
            n_noticias += 1

            # Reemplaza las afirmaciones previas (las entidades caen por CASCADE)
            conn.execute("DELETE FROM afirmaciones WHERE noticia_id = ?", (noticia_id,))

            for info in _get_analysis(noticia):
                cur = conn.execute(
                    """
                    INSERT INTO afirmaciones
                        (noticia_id, afirmacion, fuente, tipo_atribucion, certeza)
                    VALUES (?, ?, ?, ?, ?)
                    """,
                    (
                        noticia_id,
                        info["afirmacion"],
                        info.get("fuente"),
                        info.get("tipo_atribucion"),
                        info.get("certeza"),
                    ),
                )
                afirmacion_id = cur.lastrowid
                n_afirmaciones += 1

                for raw in info.get("entidades") or []:
                    entidad, tipo = _parse_entity(raw)
                    if not entidad:
                        continue
                    cur = conn.execute(
                        """
                        INSERT OR IGNORE INTO afirmacion_entidades (afirmacion_id, entidad, tipo)
                        VALUES (?, ?, ?)
                        """,
                        (afirmacion_id, entidad, tipo),
                    )
                    n_entidades += cur.rowcount

    return {
        "noticias": n_noticias,
        "afirmaciones": n_afirmaciones,
        "entidades": n_entidades,
    }


def _parse_entity(raw) -> tuple[str, str | None]:
    """
    Devuelve (nombre, tipo) de una entidad.

    Acepta el formato actual (dict o pydantic `Entidad` con `nombre` y `tipo`) y el
    formato antiguo (string suelto), en cuyo caso el tipo es None.
    """
    if hasattr(raw, "model_dump"):
        raw = raw.model_dump()
    if isinstance(raw, str):
        return raw.strip(), None
    return (raw.get("nombre") or "").strip(), raw.get("tipo")


def _get_analysis(noticia: dict) -> list[dict]:
    """
    Devuelve la lista de informaciones de una noticia enriquecida.

    Acepta objetos pydantic (`Noticia`, tal como los deja NewsEnricher) además de dicts.
    """
    analysis = noticia.get("Cartography_analysis")
    if analysis is None:
        return []
    if hasattr(analysis, "model_dump"):
        analysis = analysis.model_dump()
    informaciones = analysis.get("informaciones", [])
    return [i.model_dump() if hasattr(i, "model_dump") else i for i in informaciones]


