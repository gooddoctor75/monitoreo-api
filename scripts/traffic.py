import requests
import time
import random

BASE_URL = "http://localhost:3000"

ENDPOINTS = [
    "/",
    "/api/datos",
    "/api/lento",
    "/api/estado",
    "/api/error",
    "/api/usuarios",
]

# Pesos — /api/lento y /api/error se llaman menos seguido
PESOS = [0.25, 0.25, 0.10, 0.20, 0.10, 0.10]

print("=" * 45)
print("  Generando tráfico sintético")
print("  Ctrl+C para detener")
print("=" * 45)

contador = 0
errores = 0

while True:
    endpoint = random.choices(ENDPOINTS, weights=PESOS, k=1)[0]
    url = BASE_URL + endpoint

    try:
        inicio = time.time()
        response = requests.get(url, timeout=10)
        duracion = round(time.time() - inicio, 2)
        contador += 1

        if response.status_code >= 400:
            errores += 1
            print(f"[{contador}] ❌ GET {endpoint} → {response.status_code} ({duracion}s) | Errores: {errores}")
        else:
            print(f"[{contador}] ✅ GET {endpoint} → {response.status_code} ({duracion}s)")

    except Exception as e:
        errores += 1
        print(f"[{contador}] ⚠️  Error en {endpoint}: {e}")

    time.sleep(random.uniform(0.5, 1.5))