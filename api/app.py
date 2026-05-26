from fastapi import FastAPI, Response
from prometheus_client import Counter, Histogram, Gauge, generate_latest, CONTENT_TYPE_LATEST
import time
import random

app = FastAPI(title="API Monitoreo")

# ── MÉTRICAS PROMETHEUS ──────────────────────────────────────
REQUEST_COUNT = Counter(
    'http_requests_total',
    'Total de requests HTTP',
    ['method', 'endpoint', 'status']
)

REQUEST_LATENCY = Histogram(
    'http_request_duration_seconds',
    'Latencia de requests en segundos',
    ['endpoint']
)

ACTIVE_REQUESTS = Gauge(
    'http_active_requests',
    'Requests activos en este momento'
)

# ── ENDPOINTS ────────────────────────────────────────────────

@app.get("/")
def inicio():
    ACTIVE_REQUESTS.inc()
    start = time.time()
    
    REQUEST_COUNT.labels(method='GET', endpoint='/', status='200').inc()
    REQUEST_LATENCY.labels(endpoint='/').observe(time.time() - start)
    ACTIVE_REQUESTS.dec()
    
    return {"mensaje": "API de monitoreo funcionando", "version": "1.0"}


@app.get("/api/datos")
def datos_rapidos():
    ACTIVE_REQUESTS.inc()
    start = time.time()
    
    datos = [
        {"id": 1, "nombre": "Producto A", "precio": 1500},
        {"id": 2, "nombre": "Producto B", "precio": 3200},
        {"id": 3, "nombre": "Producto C", "precio": 800},
    ]
    
    REQUEST_COUNT.labels(method='GET', endpoint='/api/datos', status='200').inc()
    REQUEST_LATENCY.labels(endpoint='/api/datos').observe(time.time() - start)
    ACTIVE_REQUESTS.dec()
    
    return {"datos": datos, "total": len(datos)}


@app.get("/api/lento")
def proceso_lento():
    ACTIVE_REQUESTS.inc()
    start = time.time()
    
    # Simula procesamiento lento (2 a 3 segundos)
    tiempo_espera = random.uniform(2, 3)
    time.sleep(tiempo_espera)
    
    REQUEST_COUNT.labels(method='GET', endpoint='/api/lento', status='200').inc()
    REQUEST_LATENCY.labels(endpoint='/api/lento').observe(time.time() - start)
    ACTIVE_REQUESTS.dec()
    
    return {"mensaje": "Proceso completado", "tiempo_segundos": round(tiempo_espera, 2)}


@app.get("/api/estado")
def estado_sistema():
    ACTIVE_REQUESTS.inc()
    start = time.time()
    
    REQUEST_COUNT.labels(method='GET', endpoint='/api/estado', status='200').inc()
    REQUEST_LATENCY.labels(endpoint='/api/estado').observe(time.time() - start)
    ACTIVE_REQUESTS.dec()
    
    return {
        "estado": "ok",
        "servicios": {
            "base_datos": "conectado",
            "cache": "activo",
            "cola": "funcionando"
        }
    }


@app.get("/metrics")
def metrics():
    # Este endpoint es el que Prometheus lee cada 15 segundos
    return Response(generate_latest(), media_type=CONTENT_TYPE_LATEST)