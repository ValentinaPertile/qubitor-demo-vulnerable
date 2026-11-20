"""Falla plantada (Módulo C): MD5 para guardar contraseñas."""

import hashlib


def hashear_contrasena(contrasena: str) -> str:
    # Inseguro: MD5 tiene colisiones prácticas y es rapidísimo de forzar.
    # Usar Argon2 o bcrypt.
    return hashlib.md5(contrasena.encode()).hexdigest()
