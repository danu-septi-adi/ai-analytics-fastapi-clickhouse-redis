# Compastian Group — AI Analytics & Security Console (FastAPI + ClickHouse + Redis)

**[English](./README.md) · [Bahasa Indonesia](./README.id.md)**

Kumpulan layanan analitik AI, peramalan tren, rekomendasi produk personal untuk pengunjung, dan manajemen keamanan API. Layanan `analytics` (`:8404`) sudah dilengkapi Web Console bawaan, Swagger UI (`/docs`), ReDoc (`/redoc`), pengelola IP Allowlist, dan pembuat API Key.

## Tampilan Console UI (4 Viewport • `overflow=0px`)

| Desktop (`1440×900`) | Laptop (`1024×768`) |
| :---: | :---: |
| ![Desktop](./docs/screenshots/desktop.jpg) | ![Laptop](./docs/screenshots/laptop.jpg) |
| **Tablet (`768×1024`)** | **Mobile (`390×844` • Menu Burger)** |
| ![Tablet](./docs/screenshots/tablet.jpg) | ![Mobile](./docs/screenshots/mobile.jpg) |

## Fitur Utama

- **Console UI Bawaan (`GET /`):** Memakai logo resmi `/brand/logo-cg-dark-bg.png`, favicon, OG image, indicator bar terpisah, loader paralel, dan menu burger mobile.
- **Dokumentasi API Interaktif:** Tersedia langsung di `/docs` (Swagger UI), `/redoc` (ReDoc), dan `/openapi.json`.
- **IP / CIDR Allowlist:** Tambah/hapus aturan IP (`POST /api/v1/security/ip-allowlist`) dengan validasi `ipaddress.ip_network`.
- **API Key Generator:** Buat API Key dengan scope (`read:analytics`, `write:track`, `admin:security`), tampil tersamar (`cg_ai_****xxxx`), dan dukung pencabutan (revoke).
- **Rekomendasi AI Personal:** `POST /api/v1/ai/track` mencatat minat pengunjung, lalu `GET /api/v1/ai/recommendations` menyusun rekomendasi lintas toko.

## Cara Menjalankan

### Opsi A — Dengan Docker
```bash
git clone https://github.com/danu-septi-adi/ai-analytics-fastapi-clickhouse-redis.git
cd ai-analytics-fastapi-clickhouse-redis
docker network create compastian_mesh
docker compose up -d --build
```

### Opsi B — Tanpa Docker (Python 3.12+)
```powershell
git clone https://github.com/danu-septi-adi/ai-analytics-fastapi-clickhouse-redis.git
cd ai-analytics-fastapi-clickhouse-redis/analytics
python -m venv .venv
.\.venv\Scripts\pip install -r requirements.txt
.\.venv\Scripts\python -m uvicorn app.main:app --host 127.0.0.1 --port 8404
```

## Lisensi
MIT License © 2026 **Danu Septi Adi (Compastian Group)**.
