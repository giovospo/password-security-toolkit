"""Análisis local y orientativo de contraseñas; no guarda ni transmite datos."""
import math
import re
import string

COMMON = frozenset({'password', 'password123', '123456', '123456789', 'qwerty', 'admin', 'letmein', 'contraseña', 'contrasena', 'colombia123', 'welcome'})
SEQUENCES = ('abcdefghijklmnopqrstuvwxyz', '0123456789', 'qwertyuiop', 'asdfghjkl', 'zxcvbnm')


def analyze(password):
    """Devuelve puntuación, estimación superior de entropía y avisos.

    La entropía es solo una cota teórica del alfabeto, no mide resistencia real.
    """
    if not isinstance(password, str):
        raise TypeError('La contraseña debe ser texto')
    checks = {
        '16 caracteres o más': len(password) >= 16,
        'Mayúsculas': any(c.isupper() for c in password),
        'Minúsculas': any(c.islower() for c in password),
        'Números': any(c.isdigit() for c in password),
        'Símbolos': any(c in string.punctuation for c in password),
    }
    score = sum(checks.values())
    low = password.casefold()
    compact = re.sub(r'[^a-z0-9áéíóúñ]', '', low)
    warnings = []
    if not password:
        warnings.append('Introduce una contraseña.')
    if compact in COMMON or any(word in compact for word in ('password', 'contrasena', 'contraseña', 'qwerty')):
        warnings.append('Contiene una contraseña o expresión muy común.')
    if re.search(r'(.)\1{2,}', password):
        warnings.append('Contiene caracteres repetidos consecutivamente.')
    if any(seq[i:i+4] in low or seq[i:i+4][::-1] in low for seq in SEQUENCES for i in range(len(seq)-3)):
        warnings.append('Contiene secuencias de teclado, letras o números.')
    if re.search(r'(?:19|20)\d{2}', password):
        warnings.append('Contiene un año reconocible.')
    pool = (26 if any(c.islower() for c in password) else 0) + (26 if any(c.isupper() for c in password) else 0) + (10 if any(c.isdigit() for c in password) else 0) + (len(string.punctuation) if any(c in string.punctuation for c in password) else 0)
    bits = round(len(password) * math.log2(pool), 1) if pool else 0.0
    level = 'BAJA' if score <= 2 or warnings else ('MEDIA' if score < 5 else 'ALTA (orientativa)')
    return {'checks': checks, 'score': score, 'level': level, 'warnings': warnings, 'upper_bound_bits': bits}
