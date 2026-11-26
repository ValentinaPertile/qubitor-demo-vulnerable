"""Falla plantada (Módulo C): credencial que se borra en el commit siguiente.

El valor es INVENTADO y visiblemente falso. Este archivo se borra en el
próximo commit, pero la clave sigue en el historial de Git.
"""

LEGACY_AWS_ACCESS_KEY_ID = "AKIAFAKEHISTORIAL000"
