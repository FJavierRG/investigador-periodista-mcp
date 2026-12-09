import json
from pathlib import Path

import pytest
from pydantic import ValidationError

from investigador.models.claims import Entidad, Informacion, Noticia
from investigador.services.queries import get_connection, load_corpus_table


def _noticia(entidades):
    return {
        "id": "n1",
        "url": "https://ejemplo.com/n1",
        "medio": "ejemplo.com",
        "title": "titular",
        "date": "2026-11-01",
        "Cartography_analysis": {
            "informaciones": [
                {
                    "afirmacion": "Algo ocurrió.",
                    "fuente": "ejemplo.com",
                    "tipo_atribucion": "propia",
                    "certeza": "cierta",
                    "entidades": entidades,
                }
            ]
        },
    }


def test_entidad_rechaza_tipo_invalido():
    with pytest.raises(ValidationError):
        Entidad(nombre="Renfe", tipo="empresa")


def test_carga_entidades_con_tipo_desde_dict():
    conn = get_connection()
    resumen = load_corpus_table(
        conn,
        [_noticia([
            {"nombre": "Renfe", "tipo": "organizacion"},
            {"nombre": "Jueza instructora", "tipo": "cargo"},
        ])],
    )
    assert resumen["entidades"] == 2
    filas = conn.execute("SELECT entidad, tipo FROM afirmacion_entidades ORDER BY entidad").fetchall()
    assert [(f["entidad"], f["tipo"]) for f in filas] == [
        ("Jueza instructora", "cargo"),
        ("Renfe", "organizacion"),
    ]


def test_carga_entidades_desde_pydantic():
    corpus = [_noticia([])]
    corpus[0]["Cartography_analysis"] = Noticia(
        informaciones=[
            Informacion(
                afirmacion="Algo ocurrió.",
                fuente="ejemplo.com",
                tipo_atribucion="propia",
                certeza="cierta",
                entidades=[Entidad(nombre="Óscar Puente", tipo="persona")],
            )
        ]
    )
    conn = get_connection()
    load_corpus_table(conn, corpus)
    fila = conn.execute("SELECT entidad, tipo FROM afirmacion_entidades").fetchone()
    assert (fila["entidad"], fila["tipo"]) == ("Óscar Puente", "persona")


def test_formato_antiguo_string_deja_tipo_a_null():
    conn = get_connection()
    load_corpus_table(conn, [_noticia(["Adif"])])
    fila = conn.execute("SELECT entidad, tipo FROM afirmacion_entidades").fetchone()
    assert (fila["entidad"], fila["tipo"]) == ("Adif", None)


def test_mock_cartography_se_carga():
    ruta = Path(__file__).parent.parent / "data" / "mock_cartography.json"
    corpus = json.loads(ruta.read_text(encoding="utf-8"))
    conn = get_connection()
    resumen = load_corpus_table(conn, corpus)
    assert resumen["noticias"] == len(corpus)
