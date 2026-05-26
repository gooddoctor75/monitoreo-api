import requests
import time
import random

BASE_URL = "http://localhost:3000"

ENDPOINTS = [
    "/",
    "/api/datos",
    "/api/lento",
    "/api/estado",
]

print("Generando tráfico sintético... (Ctrl+C para detener)")
print(f"URL base: {BASE_URL}")
print("-" * 40)

contador = 0

while True:
    endpoint = random.choice(ENDPOINTS)
    url = BASE_URL + endpoint

    try:
        inicio = time.time()
        response = requests.get(url, timeout=10)
        duracion = round(time.time() - inicio, 2)

        contador += 1
        print(f"[{contador}] GET {endpoint} → {response.status_code} ({duracion}s)")

    except Exception as e:
        print(f"Error en {endpoint}: {e}")

    # Espera entre 0.5 y 2 segundos entre requests
    time.sleep(random.uniform(0.5, 2))