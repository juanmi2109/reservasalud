"""Caso sintetico temporal para comprobar la regla de Semgrep."""

from uuid import uuid4

from sqlalchemy import text


def prueba_semgrep():
    return text(f"SELECT 1 /* {uuid4().hex} */")
