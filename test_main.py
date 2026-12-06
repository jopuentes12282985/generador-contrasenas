from main import *

p = generar(20)
assert len(p) == 20 and any(c.isdigit() for c in p)
assert any(c.isupper() for c in p) and any(c in '!@#$%&*' for c in p)

print("PASS: generador-contrasenas")
