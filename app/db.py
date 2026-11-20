"""Falla plantada (Módulo C): consulta SQL armada con f-string (inyección SQL)."""

import sqlite3


def buscar_usuario(conexion: sqlite3.Connection, nombre: str):
    # Inseguro: el nombre entra directo en la consulta. Usar parámetros (?).
    consulta = f"SELECT id, nombre, email FROM usuarios WHERE nombre = '{nombre}'"
    return conexion.execute(consulta).fetchall()
