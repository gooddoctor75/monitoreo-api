from fastapi import FastAPI, Response, HTTPException
from prometheus_client import Counter, Histogram, Gauge, generate_latest, CONTENT_TYPE_LATEST
import time
import random
import psutil

app = FastAPI(title="API Monitoreo", description="API con observabilidad completa")

# ── MÉTRICAS PROMETHEUS ──────────────────────────────────────

REQUEST_COUNT = Counter(
    'http_requests_total',
    'Total de requests HTTP',
    ['method', 'endpoint', 'status']
)

REQUEST_LATENCY = Histogram(
    'http_request_duration_seconds',
    'Latencia de requests en segundos',
    ['endpoint'],
    buckets=[0.01, 0.05, 0.1, 0.5, 1.0, 2.0, 3.0, 5.0]
)

ACTIVE_REQUESTS = Gauge(
    'http_active_requests',
    'Requests activos en este momento'
)

ERROR_COUNT = Counter(
    'http_errors_total',
    'Total de errores HTTP',
    ['endpoint', 'error_type']
)

MEMORY_USAGE = Gauge(
    'app_memory_usage_bytes',
    'Uso de memoria de la aplicacion en bytes'
)

CPU_USAGE = Gauge(
    'app_cpu_usage_percent',
    'Uso de CPU en porcentaje'
)

# ── FUNCIÓN HELPER ───────────────────────────────────────────

def update_system_metrics():
    MEMORY_USAGE.set(psutil.Process().memory_info().rss)
    CPU_USAGE.set(psutil.cpu_percent(interval=None))

# ── ENDPOINTS ────────────────────────────────────────────────

@app.get("/")
def inicio():
    ACTIVE_REQUESTS.inc()
    start = time.time()
    update_system_metrics()

    REQUEST_COUNT.labels(method='GET', endpoint='/', status='200').inc()
    REQUEST_LATENCY.labels(endpoint='/').observe(time.time() - start)
    ACTIVE_REQUESTS.dec()

    return {"mensaje": "API de monitoreo funcionando", "version": "2.0", "estado": "ok"}


@app.get("/api/datos")
def datos_rapidos():
    ACTIVE_REQUESTS.inc()
    start = time.time()
    update_system_metrics()

    datos = [
        {"id": 1, "nombre": "Producto A", "precio": 1500, "stock": 50},
        {"id": 2, "nombre": "Producto B", "precio": 3200, "stock": 20},
        {"id": 3, "nombre": "Producto C", "precio": 800,  "stock": 100},
        {"id": 4, "nombre": "Producto D", "precio": 5000, "stock": 5},
    ]

    REQUEST_COUNT.labels(method='GET', endpoint='/api/datos', status='200').inc()
    REQUEST_LATENCY.labels(endpoint='/api/datos').observe(time.time() - start)
    ACTIVE_REQUESTS.dec()

    return {"datos": datos, "total": len(datos)}


@app.get("/api/lento")
def proceso_lento():
    ACTIVE_REQUESTS.inc()
    start = time.time()
    update_system_metrics()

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
    update_system_metrics()

    REQUEST_COUNT.labels(method='GET', endpoint='/api/estado', status='200').inc()
    REQUEST_LATENCY.labels(endpoint='/api/estado').observe(time.time() - start)
    ACTIVE_REQUESTS.dec()

    return {
        "estado": "ok",
        "servicios": {
            "base_datos": "conectado",
            "cache": "activo",
            "cola": "funcionando"
        },
        "memoria_mb": round(psutil.Process().memory_info().rss / 1024 / 1024, 2),
        "cpu_percent": psutil.cpu_percent(interval=None)
    }


@app.get("/api/error")
def simular_error():
    ACTIVE_REQUESTS.inc()
    start = time.time()
    update_system_metrics()

    # Simula error 500 aleatoriamente el 40% del tiempo
    if random.random() < 0.4:
        ERROR_COUNT.labels(endpoint='/api/error', error_type='500').inc()
        REQUEST_COUNT.labels(method='GET', endpoint='/api/error', status='500').inc()
        REQUEST_LATENCY.labels(endpoint='/api/error').observe(time.time() - start)
        ACTIVE_REQUESTS.dec()
        raise HTTPException(status_code=500, detail="Error interno simulado")

    REQUEST_COUNT.labels(method='GET', endpoint='/api/error', status='200').inc()
    REQUEST_LATENCY.labels(endpoint='/api/error').observe(time.time() - start)
    ACTIVE_REQUESTS.dec()

    return {"mensaje": "Esta vez no hubo error"}


@app.get("/api/usuarios")
def listar_usuarios():
    ACTIVE_REQUESTS.inc()
    start = time.time()
    update_system_metrics()

    usuarios = [
        {"id": 1, "nombre": "Ana García",    "rol": "admin"},
        {"id": 2, "nombre": "Carlos López",  "rol": "usuario"},
        {"id": 3, "nombre": "María Torres",  "rol": "usuario"},
        {"id": 4, "nombre": "Juan Pérez",    "rol": "moderador"},
    ]

    REQUEST_COUNT.labels(method='GET', endpoint='/api/usuarios', status='200').inc()
    REQUEST_LATENCY.labels(endpoint='/api/usuarios').observe(time.time() - start)
    ACTIVE_REQUESTS.dec()

    return {"usuarios": usuarios, "total": len(usuarios)}


@app.get("/metrics")
def metrics():
    update_system_metrics()
    return Response(generate_latest(), media_type=CONTENT_TYPE_LATEST)