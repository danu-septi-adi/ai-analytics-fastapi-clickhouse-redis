# Compastian Group — AI, ML, Automation & Analytics Suite (FastAPI)

![FastAPI](https://img.shields.io/badge/FastAPI-Python%203.12-009688?logo=fastapi&logoColor=white)
![ClickHouse](https://img.shields.io/badge/ClickHouse-OLAP-FFCC01?logo=clickhouse&logoColor=black)
![Redis](https://img.shields.io/badge/Redis-7-DC382D?logo=redis&logoColor=white)
![Docker](https://img.shields.io/badge/Docker-Multi--Container-2496ED?logo=docker&logoColor=white)
![License](https://img.shields.io/badge/License-MIT-green)

Intelligence & Analytics microservice suite for the **Compastian Group** ecosystem — powering live KPIs, trend forecasting, product recommendations, anomaly detection, and workflow automation for the React Command Dashboard (`admin-dashboard-react-ts`).

---

## Business Process & AI Analytics Pipeline

```mermaid
flowchart LR
    Events(["Marketplace & Order Events"]) --> MQ[["RabbitMQ"]]
    MQ --> Rust["Rust Tokio<br/>Event Processor (:8601)"]
    Rust --> CH[("ClickHouse OLAP<br/>(analytics_wh)")]
    Nest["NestJS Catalog API<br/>(:8201)"] --> FA["FastAPI Analytics<br/>(:8404)"]
    CH --> FA
    CH --> ML["FastAPI ML Service<br/>(:8402)"]
    AI["FastAPI AI Inference<br/>(:8401)"] --> Dash["React Command Dashboard<br/>(:5173)"]
    ML --> Dash
    FA --> Dash
    Auto["FastAPI Automation<br/>(:8403)"] --> MQ
```

---

## Services

| Service | Port | Store | Responsibility |
|---|---|---|---|
| `ai/` | `8401` | Redis / Model Store | AI model inference API |
| `ml/` | `8402` | ClickHouse / Model Store | Prediction & recommendation engine |
| `automation/` | `8403` | PostgreSQL / Redis | Workflow & task automation |
| `analytics/` | `8404` | ClickHouse (`analytics_wh`) | Live BI & Marketplace AI Analytics API |

### Live Analytics Endpoints (`analytics/` — Port `8404`)
- `GET /api/v1/analytics/overview`
- `GET /api/v1/analytics/sales-trend`
- `GET /api/v1/analytics/recommendations`
- `GET /api/v1/analytics/anomalies`
- `GET /api/v1/analytics/ai-summary`

*(Pulls live catalog data from NestJS `:8201` with graceful `analytics-snapshot` fallback and CORS enabled.)*

---

## Quick Start (Docker)

```bash
# Ensure shared network exists (once)
docker network create compastian_mesh

# Build and start all 4 FastAPI services
docker compose up -d --build
```

## Local Development

```powershell
cd analytics
.\.venv\Scripts\python.exe -m uvicorn app.main:app --host 127.0.0.1 --port 8404
```

## License

Released under the **[MIT License](./LICENSE)** © 2026 **Danu Septi Adi (Compastian Group)**.
