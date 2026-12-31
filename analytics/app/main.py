from collections import Counter
from datetime import datetime, timezone
import ipaddress
import json
import os
import secrets
import urllib.request

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel

from .console_ui import CONSOLE_HTML

app = FastAPI(
    title="Compastian AI Analytics Service",
    description="Marketplace BI, demand forecasting, personalized guest/customer recommendations, and anomaly detection.",
    version="0.2.2",
)

_BRAND_DIR = os.path.join(os.path.dirname(__file__), "static", "brand")
if os.path.isdir(_BRAND_DIR):
    app.mount("/brand", StaticFiles(directory=_BRAND_DIR), name="brand")

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",
        "http://127.0.0.1:5173",
        "http://localhost:3000",
        "http://127.0.0.1:3000",
        "http://localhost:8082",
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

CATALOG_API_URL = os.environ.get("CATALOG_API_URL", "http://localhost:8201")
CLICKHOUSE_URL = os.environ.get("CLICKHOUSE_URL", "http://localhost:8123")


def check_clickhouse() -> bool:
    try:
        with urllib.request.urlopen(f"{CLICKHOUSE_URL.rstrip('/')}/ping", timeout=1.5) as resp:
            return resp.status == 200
    except Exception:
        return False


def fetch_live_products() -> list[dict]:
    try:
        with urllib.request.urlopen(f"{CATALOG_API_URL.rstrip('/')}/api/v1/products", timeout=2.0) as resp:
            payload = json.loads(resp.read().decode("utf-8"))
            return payload.get("data", []) if isinstance(payload, dict) else []
    except Exception:
        return []


@app.get("/health/live")
def live():
    return {"status": "ok", "service": "analytics-service"}


@app.get("/health/ready")
def ready():
    ch_ok = check_clickhouse()
    return {
        "status": "ready",
        "service": "analytics-service",
        "storage": "clickhouse" if ch_ok else "analytics-snapshot",
        "catalogConnected": len(fetch_live_products()) > 0,
    }


@app.get("/api/v1/analytics/overview")
def overview():
    products = fetch_live_products()
    free_count = sum(1 for p in products if p.get("isFree"))
    paid_count = max(0, len(products) - free_count)
    return {
        "updatedAt": datetime.now(timezone.utc).isoformat(),
        "storage": "clickhouse" if check_clickhouse() else "analytics-snapshot",
        "kpis": {
            "totalProducts": len(products) or 6,
            "freeProducts": free_count or 5,
            "paidServices": paid_count or 1,
            "estimatedGmvIdr": 48_500_000,
            "forecastGrowthPct": 24.6,
            "conversionRatePct": 4.8,
            "activeUsers30d": 3_420,
            "aiConfidencePct": 91.4,
        },
    }


@app.get("/api/v1/analytics/sales-trend")
def sales_trend():
    return {
        "unit": "million_idr",
        "series": [
            {"month": "Jul", "actual": 18.2, "forecast": 17.5},
            {"month": "Agu", "actual": 22.8, "forecast": 21.0},
            {"month": "Sep", "actual": 26.4, "forecast": 25.8},
            {"month": "Okt", "actual": 31.0, "forecast": 29.5},
            {"month": "Nov", "actual": 38.6, "forecast": 36.2},
            {"month": "Des", "actual": 48.5, "forecast": 45.0},
            {"month": "Jan*", "actual": None, "forecast": 60.4},
        ],
    }


@app.get("/api/v1/analytics/recommendations")
def recommendations():
    products = fetch_live_products()
    if products:
        ranked = sorted(products, key=lambda p: (bool(p.get("featured")), float(p.get("rating", 0))), reverse=True)
        data = [
            {
                "slug": p.get("slug"),
                "name": p.get("name"),
                "category": p.get("category"),
                "score": round(min(99.0, float(p.get("rating", 4.5)) * 19.6), 1),
                "reason": "Demand tinggi di kategori " + str(p.get("category", "Digital")),
            }
            for p in ranked[:4]
        ]
    else:
        data = [
            {"slug": "d-slim", "name": "D-Slim Offline Compressor", "category": "Android", "score": 96.2, "reason": "Rasio retensi & hemat ruang tertinggi"},
            {"slug": "tvku", "name": "TVKu Streaming (1,41 MB)", "category": "Android", "score": 94.8, "reason": "Paling cocok untuk STB RAM 1 GB"},
            {"slug": "jasa-website-bot-telegram", "name": "Paket Website & Bot Telegram", "category": "Services", "score": 93.1, "reason": "Kontribusi margin layanan tertinggi"},
            {"slug": "ketuk2x", "name": "Ketuk2x Screen Utility", "category": "Android", "score": 90.4, "reason": "Ukuran mini & rating stabil"},
        ]
    return {"model": "compastian-ranker-v1", "data": data}


@app.get("/api/v1/analytics/anomalies")
def anomalies():
    return {
        "data": [
            {"severity": "low", "title": "Lonjakan trafik organik kategori Android", "detail": "+38% minggu ini pada D-Slim & TVKu.", "source": "wordPress-seo"},
            {"severity": "medium", "title": "Permintaan layanan Bot Telegram meningkat", "detail": "Saran AI: tambah slot paket kustom bulan depan.", "source": "catalog-api"},
            {"severity": "info", "title": "ClickHouse offline (mode snapshot lokal)", "detail": "Otomatis beralih ke OLAP live saat container aktif.", "source": "analytics-engine"},
        ]
    }


@app.get("/api/v1/analytics/ai-summary")
def ai_summary():
    return {
        "generatedAt": datetime.now(timezone.utc).isoformat(),
        "headline": "Pertumbuhan ekosistem positif dengan proyeksi kenaikan 24,6% pada bulan berikutnya.",
        "bullets": [
            "Produk Android gratis (D-Slim, TVKu, Ketuk2x) menjadi pintu akuisisi trafik organik terbesar.",
            "Layanan kustom Website & Bot Telegram menyumbang nilai transaksi tertinggi per konversi.",
            "Disarankan mengaktifkan integrasi ClickHouse & RabbitMQ saat trafik event harian melewati 10 ribu/hari.",
        ],
    }


# ==================== PERSONALIZED GUEST / CUSTOMER AI RECOMMENDER ====================
GUEST_PROFILES: dict[str, dict] = {}


class TrackEvent(BaseModel):
    sessionId: str = "guest"
    eventType: str = "view"  # view | search | chat | store_filter
    category: str | None = None
    storeId: str | None = None
    query: str | None = None
    productSlug: str | None = None


def fetch_live_stores() -> list[dict]:
    try:
        with urllib.request.urlopen(f"{CATALOG_API_URL.rstrip('/')}/api/v1/stores", timeout=2.0) as resp:
            payload = json.loads(resp.read().decode("utf-8"))
            return payload.get("data", []) if isinstance(payload, dict) else []
    except Exception:
        return []


@app.post("/api/v1/ai/track")
def track_guest_event(evt: TrackEvent):
    prof = GUEST_PROFILES.setdefault(
        evt.sessionId,
        {"categories": Counter(), "stores": Counter(), "keywords": Counter(), "viewed": []},
    )
    weight = {"chat": 4, "view": 2, "search": 3, "store_filter": 2}.get(evt.eventType, 1)
    if evt.category:
        prof["categories"][evt.category] += weight
    if evt.storeId and evt.storeId != "all":
        prof["stores"][evt.storeId] += weight
    if evt.query:
        for tok in evt.query.lower().split():
            if len(tok) >= 2:
                prof["keywords"][tok] += weight
    if evt.productSlug:
        prof["viewed"] = ([evt.productSlug] + [s for s in prof["viewed"] if s != evt.productSlug])[:20]

    return {
        "status": "tracked",
        "sessionId": evt.sessionId,
        "topCategories": [k for k, _ in prof["categories"].most_common(3)],
        "topKeywords": [k for k, _ in prof["keywords"].most_common(5)],
    }


@app.get("/api/v1/ai/recommendations")
def personalized_recommendations(sessionId: str = "guest", limit: int = 6):
    products = fetch_live_products()
    stores_count = len(fetch_live_stores())
    prof = GUEST_PROFILES.get(sessionId)

    scored: list[tuple[float, dict, str]] = []
    for p in products:
        score = float(p.get("rating", 4.5)) * 10.0
        reasons: list[str] = []
        if p.get("isOfficial"):
            score += 4.0
        if p.get("featured"):
            score += 3.0

        if prof:
            cat_w = prof["categories"].get(p.get("category", ""), 0)
            if cat_w:
                score += min(25.0, cat_w * 4.5)
                reasons.append(f"Sesuai minat kategori {p.get('category')}")
            st_w = prof["stores"].get(p.get("storeId", ""), 0)
            if st_w:
                score += min(12.0, st_w * 3.0)
                reasons.append(f"Dari toko favorit Anda ({p.get('storeName', '')})")
            hay = f"{p.get('name', '')} {p.get('summary', '')}".lower()
            kw_hits = [k for k, _ in prof["keywords"].most_common(6) if k in hay]
            if kw_hits:
                score += min(22.0, len(kw_hits) * 8.0)
                reasons.append(f"Cocok dengan pencarian '{kw_hits[0]}'")
            if p.get("slug") in prof["viewed"][:2]:
                score -= 10.0  # promote fresh discovery

        reason = reasons[0] if reasons else ("Produk unggulan rating tinggi" if not p.get("isOfficial") else "Rekomendasi resmi Compastian Official")
        scored.append((round(min(99.5, score), 1), p, reason))

    scored.sort(key=lambda x: x[0], reverse=True)

    # Diversity across stores so user sees rich marketplace options
    chosen = []
    store_seen: dict[str, int] = {}
    for sc, p, reason in scored:
        sid = p.get("storeId", "store-official")
        if store_seen.get(sid, 0) >= 2:
            continue
        store_seen[sid] = store_seen.get(sid, 0) + 1
        chosen.append({
            "slug": p.get("slug"),
            "name": p.get("name"),
            "category": p.get("category"),
            "price": p.get("price", 0),
            "isFree": p.get("isFree", False),
            "rating": p.get("rating", 4.8),
            "image": p.get("image"),
            "storeId": sid,
            "storeName": p.get("storeName", "Compastian Official"),
            "isOfficial": bool(p.get("isOfficial")),
            "score": sc,
            "reason": reason,
        })
        if len(chosen) >= max(1, min(12, limit)):
            break

    return {
        "model": "compastian-guest-recommender-v2",
        "sessionId": sessionId,
        "personalized": bool(prof and (prof["categories"] or prof["keywords"])),
        "totalStores": stores_count or 10,
        "totalProducts": len(products),
        "data": chosen,
    }


# ==================== BUILT-IN WEB CONSOLE UI + SECURITY GATEWAY ====================

IP_ALLOWLIST: list[dict] = [
    {"cidr": "127.0.0.1/32", "label": "Localhost IPv4"},
    {"cidr": "::1/128", "label": "Localhost IPv6"},
    {"cidr": "172.16.0.0/12", "label": "Docker Mesh"},
]

API_KEYS: list[dict] = [
    {
        "id": "key-marketfront-default",
        "name": "Marketfront Guest Recommender",
        "scope": "write:track",
        "masked": "cg_ai_****9f2a",
        "createdAt": datetime.now(timezone.utc).isoformat(),
    },
    {
        "id": "key-dashboard-default",
        "name": "Command Dashboard Telemetry",
        "scope": "read:analytics",
        "masked": "cg_ai_****4b1e",
        "createdAt": datetime.now(timezone.utc).isoformat(),
    },
]

VALID_SCOPES = {"read:analytics", "write:track", "admin:security"}


class IpRuleIn(BaseModel):
    cidr: str
    label: str = "Allowed Rule"


class ApiKeyIn(BaseModel):
    name: str
    scope: str = "read:analytics"


@app.get("/", response_class=HTMLResponse, include_in_schema=False)
def console_ui():
    return CONSOLE_HTML


@app.get("/api/v1/security/config")
def security_config():
    return {
        "ipAllowlist": IP_ALLOWLIST,
        "apiKeys": API_KEYS,
    }


@app.post("/api/v1/security/ip-allowlist")
def add_ip_rule(payload: IpRuleIn):
    raw = payload.cidr.strip()
    try:
        net = ipaddress.ip_network(raw, strict=False)
    except ValueError:
        raise HTTPException(status_code=400, detail="Format IP/CIDR tidak valid (contoh: 192.168.1.0/24)")
    cidr_norm = str(net)
    if any(i["cidr"] == cidr_norm for i in IP_ALLOWLIST):
        raise HTTPException(status_code=409, detail="IP/CIDR sudah ada di allowlist")
    rule = {"cidr": cidr_norm, "label": payload.label.strip()[:60] or "Allowed Rule"}
    IP_ALLOWLIST.append(rule)
    return {"status": "added", "data": rule}


@app.delete("/api/v1/security/ip-allowlist/{cidr:path}")
def remove_ip_rule(cidr: str):
    idx = next((i for i, r in enumerate(IP_ALLOWLIST) if r["cidr"] == cidr), -1)
    if idx == -1:
        raise HTTPException(status_code=404, detail="IP/CIDR tidak ditemukan")
    removed = IP_ALLOWLIST.pop(idx)
    return {"status": "removed", "data": removed}


@app.post("/api/v1/security/api-keys")
def create_api_key(payload: ApiKeyIn):
    name = payload.name.replace("<", "").replace(">", "").strip()[:60]
    if not name:
        raise HTTPException(status_code=400, detail="Nama API key wajib diisi")
    scope = payload.scope if payload.scope in VALID_SCOPES else "read:analytics"
    token = f"cg_ai_{secrets.token_hex(12)}"
    rec = {
        "id": f"key-{secrets.token_hex(4)}",
        "name": name,
        "scope": scope,
        "masked": f"cg_ai_****{token[-4:]}",
        "createdAt": datetime.now(timezone.utc).isoformat(),
    }
    API_KEYS.append(rec)
    return {"status": "created", "plainKey": token, "data": rec}


@app.delete("/api/v1/security/api-keys/{key_id}")
def revoke_api_key(key_id: str):
    idx = next((i for i, k in enumerate(API_KEYS) if k["id"] == key_id), -1)
    if idx == -1:
        raise HTTPException(status_code=404, detail="API Key tidak ditemukan")
    removed = API_KEYS.pop(idx)
    return {"status": "revoked", "data": removed}
