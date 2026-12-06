"""Local password generation using cryptographic randomness."""

import secrets, string

def generar(longitud=16):
    if longitud < 12: raise ValueError('Mínimo 12 caracteres')
    grupos = [string.ascii_lowercase, string.ascii_uppercase, string.digits, '!@#$%&*']
    chars = [secrets.choice(g) for g in grupos]
    chars += [secrets.choice(''.join(grupos)) for _ in range(longitud-4)]
    secrets.SystemRandom().shuffle(chars)
    return ''.join(chars)
