"""Fallas plantadas (Módulo C): RSA de 1024 bits y AES en modo ECB."""

from Crypto.Cipher import AES
from Crypto.PublicKey import RSA


def generar_clave_rsa_debil():
    # Inseguro: 1024 bits se factorizan con recursos clásicos. Mínimo 3072.
    return RSA.generate(1024)


def cifrar_ecb(clave: bytes, datos: bytes) -> bytes:
    # Inseguro: ECB cifra igual los bloques iguales y filtra patrones. Usar GCM.
    return AES.new(clave, AES.MODE_ECB).encrypt(datos)
