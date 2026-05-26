# Sistema de Monitoreo y Observabilidad

**Nombre:** Brayan andres sierra zambrano  
**Código:** 202010016601  
**Curso:** Herramientas y Visualización de Datos

## Descripción

Sistema de monitoreo completo usando Docker, Prometheus y Grafana para una API REST desarrollada con FastAPI (Python). Permite observar en tiempo real métricas de rendimiento como throughput, latencia y requests por endpoint.

## Arquitectura

## Requisitos

- Docker Desktop
- Docker Compose v2+
- Python 3.x (para el script de tráfico)

## Instalación y ejecución

### 1. Clonar el repositorio

```bash
git clone [URL del repositorio]
cd monitoreo-api
```

### 2. Levantar los servicios

```bash
docker compose up --build
```

### 3. Verificar servicios

| Servicio    | URL                         |
|-------------|-----------------------------|
| API REST    | http://localhost:3000       |
| Prometheus  | http://localhost:9090       |
| Grafana     | http://localhost:3001       |

## Endpoints de la API

| Método | Endpoint      | Descripción                        |
|--------|---------------|------------------------------------|
| GET    | /             | Endpoint principal de bienvenida   |
| GET    | /api/datos    | Retorna lista de productos         |
| GET    | /api/lento    | Simula proceso lento (2-3 seg)     |
| GET    | /api/estado   | Estado de los servicios del sistema|
| GET    | /metrics      | Métricas en formato Prometheus     |

## Métricas implementadas

| Métrica | Tipo | Descripción |
|---------|------|-------------|
| `http_requests_total` | Counter | Total de requests por endpoint y status |
| `http_request_duration_seconds` | Histogram | Latencia de cada request |
| `http_active_requests` | Gauge | Requests activos en tiempo real |

## Queries PromQL del Dashboard

```promql
# Throughput - Requests por segundo
sum(rate(http_requests_total[1m]))

# Latencia promedio por endpoint
rate(http_request_duration_seconds_sum[1m]) / rate(http_request_duration_seconds_count[1m])

# Requests por endpoint
sum by (endpoint) (rate(http_requests_total[1m]))
```

## Script de tráfico sintético

```bash
cd scripts
python traffic.py
```

Genera requests automáticos cada 0.5-2 segundos a todos los endpoints.

## Detener los servicios

```bash
docker compose down
```

Para eliminar también los volúmenes de datos:

```bash
docker compose down -v
```