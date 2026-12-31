# Compastian Group — AI, ML, Automation & Analytics Suite (FastAPI)

**[English](./README.md) · [Bahasa Indonesia](./README.id.md)**

![FastAPI](https://img.shields.io/badge/FastAPI-Python%203.12-009688?logo=fastapi&logoColor=white)
![ClickHouse](https://img.shields.io/badge/ClickHouse-OLAP-FFCC01?logo=clickhouse&logoColor=black)
![Redis](https://img.shields.io/badge/Redis-7-DC382D?logo=redis&logoColor=white)
![Docker](https://img.shields.io/badge/Docker-Multi--Container-2496ED?logo=docker&logoColor=white)
![License](https://img.shields.io/badge/License-MIT-green)

Intelligence & Analytics microservice suite for the **Compastian Group** ecosystem — now including a **built-in Obsidian Glass Web Console UI (`/`), Swagger UI (`/docs`), ReDoc (`/redoc`), IP Allowlist Manager, and API Key Generator** alongside live KPIs, trend forecasting, and personalized guest recommendations.

---

## Screenshots (Built-in API Console UI • `http://127.0.0.1:8404/`)

| Desktop (`1440×900`) | Laptop (`1024×768`) |
| :---: | :---: |
| ![Desktop](./docs/screenshots/desktop.jpg) | ![Laptop](./docs/screenshots/laptop.jpg) |
| **Tablet (`768×1024`)** | **Mobile (`390×844` • `0px` Overflow)** |
| ![Tablet](./docs/screenshots/tablet.jpg) | ![Mobile](./docs/screenshots/mobile.jpg) |

---

## Security Console & API Documentation (`v0.2.1`)
- **Web Console UI (`GET /`):** Separated Status Indicator Bar, live KPI cards (`storage`, `total products`, `IP allowlist`, `active API keys`), and endpoint registry table.
- **Interactive Docs:** **Swagger UI** (`/docs`), **ReDoc** (`/redoc`), and **OpenAPI JSON** (`/openapi.json`).
- **IP Allowlist Manager:** `GET /api/v1/security/config`, `POST /api/v1/security/ip-allowlist` (strict CIDR validation), `DELETE /api/v1/security/ip-allowlist/{cidr}`.
- **API Key Generator & Scopes:** `POST /api/v1/security/api-keys` (`read:analytics`, `write:track`, `admin:security`), masked display (`cg_ai_****xxxx`), and `DELETE /api/v1/security/api-keys/{key_id}`.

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

### System Data Handling Workflow

```mermaid
sequenceDiagram
    participant Biz as Commerce / Catalog Services
    participant MQ as RabbitMQ Broker
    participant Rust as Rust Event Processor (:8601)
    participant CH as ClickHouse (analytics_wh)
    participant Nest as NestJS Catalog (:8201)
    participant FA as FastAPI Analytics (:8404)
    participant Dash as React Dashboard (:5173)

    Biz->>MQ: Publish Domain Events (Order, Lead, View)
    MQ->>Rust: Consume Events (Async + Backpressure)
    Rust->>CH: Batch Insert Event Metrics

    Dash->>FA: GET /api/v1/analytics/{overview,sales-trend,recommendations,anomalies,ai-summary}
    FA->>Nest: Fetch Live Catalog Snapshot (:8201/api/v1/products)
    alt Live Dependencies Reachable
        Nest-->>FA: Current Product & Service Items
        CH-->>FA: Aggregated Time-Series & KPIs
    else Fallback Mode
        FA-->>FA: Return Structured analytics-snapshot Data
    end
    FA-->>Dash: 200 OK JSON (CORS Enabled) with Source Metadata
```

---

## Services

| Service | Port | Store | Responsibility |
|---|---|---|---|
| `ai/` | `8401` | Redis / Model Store | AI model inference API |
| `ml/` | `8402` | ClickHouse / Model Store | Prediction & recommendation engine |
| `automation/` | `8403` | PostgreSQL / Redis | Workflow & task automation |
| `analytics/` | `8404` | ClickHouse (`analytics_wh`) | Live BI & Marketplace AI Analytics API |

### Live Analytics & AI Recommender Endpoints (`analytics/` — Port `8404`)
- `POST /api/v1/ai/track` — tracks guest/customer behavior (`view`, `search`, `chat`, `store_filter`)
- `GET /api/v1/ai/recommendations?sessionId=...` — personalized multi-store product recommendations
- `GET /api/v1/analytics/overview`
- `GET /api/v1/analytics/sales-trend`
- `GET /api/v1/analytics/recommendations`
- `GET /api/v1/analytics/anomalies`
- `GET /api/v1/analytics/ai-summary`

*(Pulls live catalog data from NestJS `:8201` with graceful `analytics-snapshot` fallback and CORS enabled.)*

---

## Setup Tutorial

### Option A — With Docker (Recommended)

**Prerequisites:** Docker Desktop / Docker Engine + Compose v2.

```bash
# 1. Clone repo
git clone https://github.com/danu-septi-adi/ai-analytics-fastapi-clickhouse-redis.git
cd ai-analytics-fastapi-clickhouse-redis

# 2. Create shared ecosystem network (once)
docker network create compastian_mesh

# 3. Build and start all 4 FastAPI services (8401–8404)
docker compose up -d --build
```

### Option B — Without Docker (Local Python)

**Prerequisites:** Python `3.11+`.

```powershell
# 1. Clone repo
git clone https://github.com/danu-septi-adi/ai-analytics-fastapi-clickhouse-redis.git
cd ai-analytics-fastapi-clickhouse-redis/analytics

# 2. Create virtualenv & install dependencies
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt

# 3. Run Analytics API (port 8404)
.\.venv\Scripts\python.exe -m uvicorn app.main:app --host 127.0.0.1 --port 8404
```

*(Repeat inside `ai/` `:8401`, `ml/` `:8402`, or `automation/` `:8403`.)*

- **Interactive Swagger Docs:** `http://127.0.0.1:8404/docs`

## License

Released under the **[MIT License](./LICENSE)** © 2026 **Danu Septi Adi (Compastian Group)**.
