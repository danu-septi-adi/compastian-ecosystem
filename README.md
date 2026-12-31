# Compastian Group — Unified Polyglot Ecosystem (`compastian-ecosystem`)

**[English](./README.md) · [Bahasa Indonesia](./README.id.md)**

![Compastian Group](https://img.shields.io/badge/Compastian%20Group-All--in--One%20Ecosystem-FF6A1A)
![Repositories](https://img.shields.io/badge/Public%20Repos-11-10B981)
![Microservices](https://img.shields.io/badge/Microservices-19-FFB020)
![Databases](https://img.shields.io/badge/Open--Source%20DBs-6-38BDF8)
![Docker](https://img.shields.io/badge/Docker-Compose%20Mesh-2496ED?logo=docker&logoColor=white)
![License](https://img.shields.io/badge/License-MIT-green)

All-in-one orchestration hub for the **Compastian Group** polyglot **Marketplace, ERP, CRM, Commerce, Realtime Streaming & AI Analytics** ecosystem — uniting **11 standalone public repositories**, **19 microservices**, and **6 free/open-source databases** under a unified **Obsidian & Solar Copper** optical-glass design system.

> **Private Brand Assets:** Official logos, favicons, OG cards, and design tokens live in the separate **PRIVATE** repo `danu-septi-adi/compastian-brand-assets`. All `.env`, `CREDENTIALS.local.md`, internal prompt files, and scratch artifacts are strictly excluded via `.gitignore`.

---

## Ecosystem Architecture

```mermaid
flowchart TB
    subgraph Clients["Frontend & Corporate Web"]
        WP["Company Profile (WordPress :8082)"]
        MF["Marketfront (Next.js 16 :3000)"]
        CMD["Command Dashboard (React 19 :5173)"]
    end

    subgraph Core["Core Polyglot APIs & Consoles"]
        CAT["Catalog & Global RBAC (NestJS :8201)"]
        AI["AI Analytics & Security Console (FastAPI :8404)"]
        GO_INT["Integration (Go Gin :8501)"]
        GO_WH["Webhook & DLQ (Go Gin :8502)"]
        GO_SRCH["Search DSL Engine (Go Gin :8503)"]
        DOT["Reporting & CSV (.NET 10 :8701)"]
        ERP["ERP Core (Laravel :8101–8105)"]
        COM["Commerce Engine (Spring Boot :8301–8303)"]
        RT["Realtime Events (Rust Tokio :8601–8602)"]
    end

    subgraph Data["Free / Open-Source Data & Infra"]
        MY[("MySQL 8")]
        PG[("PostgreSQL 16")]
        MG[("MongoDB 7")]
        RD[("Redis 7")]
        ES[("Elasticsearch 8")]
        CH[("ClickHouse OLAP")]
        MQ[["RabbitMQ"]]
    end

    WP --> GO_INT
    WP --> GO_SRCH
    MF --> CAT
    MF --> AI
    MF --> GO_SRCH
    CMD --> AI
    CMD --> CAT
    CMD --> GO_SRCH
    CMD --> DOT
    CAT --> MG
    WP --> MY
    DOT --> PG
    AI --> CH
    AI --> RD
    GO_SRCH --> ES
    RT --> MQ
```

---

## All 11 Public Repositories Matrix

| # | Repository | Stack & Port | Latest Release | Branded UI / Console |
| :-: | :--- | :--- | :---: | :---: |
| 1 | [`company-profile-wordpress-mysql`](https://github.com/danu-septi-adi/company-profile-wordpress-mysql) | WordPress + MySQL (`:8082`) | `v0.1.3` | Bilingual `ID/EN`, `☰` Burger, 4-Viewport |
| 2 | [`customer-portal-nextjs-ts`](https://github.com/danu-septi-adi/customer-portal-nextjs-ts) | Next.js 16 Turbopack (`:3000`) | `v0.2.7` | 10 Stores, 200 Products, Auth, Auto-Role Chat |
| 3 | [`admin-dashboard-react-ts`](https://github.com/danu-septi-adi/admin-dashboard-react-ts) | React 19 + Vite (`:5173`) | `v0.1.6` | AI KPIs, Table Pagination, **Super Global Admin** |
| 4 | [`product-catalog-nestjs-mongodb`](https://github.com/danu-septi-adi/product-catalog-nestjs-mongodb) | NestJS + MongoDB (`:8201`) | `v0.2.7` | RBAC, Store Isolation `403`, Branded Console |
| 5 | [`ai-analytics-fastapi-clickhouse-redis`](https://github.com/danu-septi-adi/ai-analytics-fastapi-clickhouse-redis) | FastAPI + ClickHouse (`:8404`) | `v0.2.3` | Swagger, ReDoc, IP Allowlist, API Keys |
| 6 | [`integration-search-go-gin-elasticsearch-redis`](https://github.com/danu-septi-adi/integration-search-go-gin-elasticsearch-redis) | Go Gin (`:8501/:8502/:8503`) | `v0.1.2` | Search DSL Tester, Webhook DLQ, Event Queue |
| 7 | [`reporting-api-aspnet-core-postgresql`](https://github.com/danu-septi-adi/reporting-api-aspnet-core-postgresql) | ASP.NET Core 10 (`:8701`) | `v0.1.2` | Revenue KPIs, Reports Table, CSV Export |
| 8 | [`erp-core-laravel-postgresql-mysql`](https://github.com/danu-septi-adi/erp-core-laravel-postgresql-mysql) | 5× Laravel 12 (`:8101–8105`) | `v0.1.0` | Identity, Org, HR, CRM, Admin |
| 9 | [`commerce-engine-springboot-postgresql-mysql`](https://github.com/danu-septi-adi/commerce-engine-springboot-postgresql-mysql) | 3× Spring Boot 21 (`:8301–8303`) | `v0.1.0` | Order, Inventory, Billing (Saga) |
| 10 | [`event-realtime-rust-tokio-redis-clickhouse`](https://github.com/danu-septi-adi/event-realtime-rust-tokio-redis-clickhouse) | Rust Tokio Axum (`:8601–8602`) | `v0.1.0` | Event Processor & Realtime Broadcast |
| 11 | [`platform-infra-docker-kong-rabbitmq`](https://github.com/danu-septi-adi/platform-infra-docker-kong-rabbitmq) | Docker, Kong, RabbitMQ, Prom | `v0.1.0` | Gateway, Init SQL, ADRs, CI Template |

---

## Setup Tutorial

### Option A — With Docker (All-in-One Recommended)

**Prerequisites:** Docker Desktop / Docker Engine + Compose v2.

```bash
# 1. Clone this all-in-one orchestration hub
git clone https://github.com/danu-septi-adi/compastian-ecosystem.git
cd compastian-ecosystem

# 2. Clone all 11 standalone public repositories
# Windows (PowerShell):
.\clone-all.ps1
# Linux / macOS:
chmod +x clone-all.sh && ./clone-all.sh

# 3. Prepare environment file
cp .env.example .env

# 4. Create shared Docker mesh network (once)
docker network create compastian_mesh

# 5. Start the ecosystem (choose profiles as needed)
docker compose -f docker-compose.ecosystem.yml --profile core --profile data-polyglot up -d --build

# 6. Stop all containers
docker compose -f docker-compose.ecosystem.yml down
```

### Option B — Without Docker (Lightweight Local Native Mode)

Every core service gracefully supports **Standalone Fallback** (`memory-fallback` / `analytics-snapshot`) when external databases are offline.

**Prerequisites:** Node.js `20+`, Python `3.12+`, Go `1.22+`, .NET `10 SDK`.

```powershell
# 1. Clone all 11 repos first
.\clone-all.ps1

# 2. NestJS Catalog + Global RBAC (:8201)
cd product-catalog-nestjs-mongodb/catalog; npm install; npm run build; npm run start:prod

# 3. Next.js Marketfront (:3000)
cd customer-portal-nextjs-ts; npm install; npm run build; npm run start -- -p 3000

# 4. React Command Dashboard (:5173)
cd admin-dashboard-react-ts; npm install; npm run build; npm run preview -- --port 5173 --strictPort

# 5. FastAPI AI Analytics & Security Console (:8404)
cd ai-analytics-fastapi-clickhouse-redis/analytics
python -m venv .venv; .\.venv\Scripts\pip install -r requirements.txt
.\.venv\Scripts\python -m uvicorn app.main:app --host 127.0.0.1 --port 8404

# 6. Go Gin Suite (:8501 / :8502 / :8503)
cd integration-search-go-gin-elasticsearch-redis/search; go build -o bin/search.exe .; ./bin/search.exe

# 7. ASP.NET Core 10 Reporting Console (:8701)
cd reporting-api-aspnet-core-postgresql/reporting; dotnet build -c Release; dotnet bin/Release/net10.0/Compastian.Reporting.dll
```

---

## Demo Credentials (Password for All: `demo1234`)

| Role | Email | Allowed Platforms | Notes |
| :--- | :--- | :--- | :--- |
| **Super Global Admin** | `superadmin@compastian.com` | `*` *(All Platforms)* | Full Team & Access RBAC Manager in Command Dashboard |
| **Team Ops Compastian** | `team@compastian.com` | `marketfront`, `command_dashboard`, `catalog_api`, `analytics_api` | Can manage system Settings, blocked from `/admin/users` (`403`) |
| **Seller Official** | `seller@compastian.com` | `marketfront` | Owner of `Compastian Official` (`store-official`) |
| **Seller Mitra** | `raka@nusantara.id` | `marketfront` | Owner of `Nusantara Web Studio` (`store-nusantara-web`) |
| **Buyer Demo** | `buyer@compastian.com` | `marketfront` | Public buyer (blocked from `command_dashboard` `403`) |

> **Security Highlights:** `crypto.scryptSync` + per-user random salt + `timingSafeEqual`, HMAC-SHA256 tokens, strict multi-tenant store ownership (`HTTP 403` cross-store), server-derived **auto-role verified chat** (no manual role spoofing), XSS/URL protocol whitelist (`safeHref`), and FastAPI IP/CIDR Allowlist + scoped API Keys.

---

## Why Docker Compose (Instead of Kubernetes)?
For local development and single-VPS deployment, **Docker Compose** uses a fraction of the RAM/CPU required by a Kubernetes control plane (`+2–4 GB` RAM overhead). When scaling horizontally across multi-node cloud clusters, each service's `Dockerfile` and Compose contract maps directly to Kubernetes `Deployment` + `Service` + `Ingress` manifests.

## License

Released under the **[MIT License](./LICENSE)** © 2026 **Danu Septi Adi (Compastian Group)**.
