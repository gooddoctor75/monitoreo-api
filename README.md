# Sistema de Monitoreo y Observabilidad

![Docker](https://img.shields.io/badge/Docker-2496ED?style=for-the-badge&logo=docker&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-009688?style=for-the-badge&logo=fastapi&logoColor=white)
![Prometheus](https://img.shields.io/badge/Prometheus-E6522C?style=for-the-badge&logo=prometheus&logoColor=white)
![Grafana](https://img.shields.io/badge/Grafana-F46800?style=for-the-badge&logo=grafana&logoColor=white)
![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)

> Sistema de monitoreo completo usando Docker, Prometheus y Grafana para una API REST desarrollada con FastAPI. Permite observar en tiempo real métricas de rendimiento, errores, memoria y CPU.

**Nombre:** Brayan Andres Sierra Zambrano 

**Código:** 202010016601 

**Materia:** Herramientas y Visualización de Datos — Fundación Universitaria Los Libertadores

---

## Tabla de contenidos

- [Arquitectura](#arquitectura)
- [Requisitos](#requisitos)
- [Instalación](#instalación)
- [Servicios](#servicios)
- [Endpoints](#endpoints)
- [Métricas](#métricas)
- [Dashboard](#dashboard)
- [Alertas](#alertas)
- [Tráfico Sintético](#tráfico-sintético)
- [Queries PromQL](#queries-promql)

---

## Arquitectura

---

## Requisitos

| Herramienta | Versión mínima |
|-------------|---------------|
| Docker Desktop | 24.x+ |
| Docker Compose | v2.x+ |
| Python | 3.8+ (solo para script de tráfico) |

---

## Instalación y ejecución

### 1. Clonar el repositorio

```bash
git clone https://github.com/gooddoctor75/monitoreo-api.git
cd monitoreo-api
```

### 2. Levantar todos los servicios

```bash
docker compose up --build
```

### 3. Verificar que todo está corriendo

```bash
docker compose ps
```

### 4. Detener los servicios

```bash
# Solo detener
docker compose down

# Detener y eliminar volúmenes
docker compose down -v
```

---

## Servicios

| Servicio | URL | Descripción |
|----------|-----|-------------|
| API REST | http://localhost:3000 | API principal con métricas |
| Prometheus | http://localhost:9090 | Recolección de métricas |
| Grafana | http://localhost:3001 | Visualización de dashboards |

**Credenciales Grafana:**
- Usuario: `admin`
- Contraseña: `admin`

---

## Endpoints de la API

| Método | Endpoint | Descripción | Latencia aprox. |
|--------|----------|-------------|-----------------|
| GET | `/` | Bienvenida y estado general | ~10ms |
| GET | `/api/datos` | Lista de productos | ~15ms |
| GET | `/api/lento` | Simula proceso pesado | 2000-3000ms |
| GET | `/api/estado` | Estado de servicios internos | ~10ms |
| GET | `/api/error` | Simula errores 500 (40% del tiempo) | ~10ms |
| GET | `/api/usuarios` | Lista de usuarios del sistema | ~10ms |
| GET | `/metrics` | Métricas en formato Prometheus | ~5ms |

---

## Métricas implementadas

| Métrica | Tipo | Descripción |
|---------|------|-------------|
| `http_requests_total` | Counter | Total de requests por endpoint y status HTTP |
| `http_request_duration_seconds` | Histogram | Latencia de cada request con percentiles |
| `http_active_requests` | Gauge | Requests siendo procesados en tiempo real |
| `http_errors_total` | Counter | Total de errores por endpoint y tipo |
| `app_memory_usage_bytes` | Gauge | Memoria RAM usada por la aplicación |
| `app_cpu_usage_percent` | Gauge | Porcentaje de CPU usado |

---

##  Dashboard de Grafana

El dashboard **"Dashboard Monitoreo API"** incluye 6 paneles:

| Panel | Tipo | Query |
|-------|------|-------|
| Requests por Segundo | Time series | `sum(rate(http_requests_total[1m]))` |
| Latencia Promedio | Time series | `rate(duration_sum[1m]) / rate(duration_count[1m])` |
| Requests por Endpoint | Bar gauge | `sum by (endpoint)(rate(http_requests_total[1m]))` |
| Tasa de Errores (500) | Stat | `sum(rate(http_requests_total{status="500"}[5m]))` |
| Memoria Usada (MB) | Gauge | `app_memory_usage_bytes / 1024 / 1024` |
| Uso de CPU (%) | Gauge | `app_cpu_usage_percent` |

---

## Alertas configuradas

| Alerta | Condición | Severidad |
|--------|-----------|-----------|
| `LatenciaAltaDetectada` | Latencia > 1.5s por 30s | Warning |
| `TasaErroresAlta` | Errores > 0.05/s por 30s | Critical |
| `UsoMemoriaAlto` | Memoria > 100MB por 1min | Warning |

Verificar alertas en: http://localhost:9090/alerts

---

## Tráfico Sintético

```bash
cd scripts
python traffic.py
```

El script genera requests automáticos cada 0.5-1.5 segundos a todos los endpoints con pesos configurados para simular tráfico real.

---

## Queries PromQL útiles

```promql
# Requests por segundo total
sum(rate(http_requests_total[1m]))

# Latencia promedio por endpoint
rate(http_request_duration_seconds_sum[1m]) / rate(http_request_duration_seconds_count[1m])

# Tasa de errores
sum(rate(http_requests_total{status="500"}[5m]))

# Requests por endpoint
sum by (endpoint) (rate(http_requests_total[1m]))

# Memoria en MB
app_memory_usage_bytes / 1024 / 1024

# CPU
app_cpu_usage_percent
```

---