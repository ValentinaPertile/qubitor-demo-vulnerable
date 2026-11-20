"""Falla plantada (Módulo C): eval() sobre input del usuario."""


def calcular(expresion: str):
    # Inseguro: eval ejecuta cualquier código que mande el usuario.
    # Usar ast.literal_eval o un parser propio.
    return eval(expresion)
