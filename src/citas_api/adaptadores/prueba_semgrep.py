"""Caso sintético temporal para comprobar la regla de Semgrep."""

from sqlalchemy import text


def prueba_semgrep():
    consulta = "SELECT 1"
    return text(consulta)
