# Compastian Group — Ekosistem Polyglot Terpadu (`compastian-ecosystem`)

**[English](./README.md) · [Bahasa Indonesia](./README.id.md)**

![Compastian Group](https://img.shields.io/badge/Compastian%20Group-All--in--One%20Ecosystem-FF6A1A)
![Repositories](https://img.shields.io/badge/Public%20Repos-11-10B981)
![Microservices](https://img.shields.io/badge/Microservices-19-FFB020)
![Databases](https://img.shields.io/badge/Open--Source%20DBs-6-38BDF8)
![Docker](https://img.shields.io/badge/Docker-Compose%20Mesh-2496ED?logo=docker&logoColor=white)
![License](https://img.shields.io/badge/License-MIT-green)

Repository ini mengumpulkan seluruh orkestrasi ekosistem **Compastian Group**: Marketplace multi-toko, ERP, CRM, Commerce Engine, streaming event realtime, dan analitik AI. Totalnya ada **11 repository publik**, **19 microservices**, dan **6 database open-source** yang memakai tampilan **Obsidian & Solar Copper** yang seragam.

> **Aset Brand Private:** Logo resmi, favicon, kartu OG, dan design token disimpan terpisah di repository **PRIVATE** `danu-septi-adi/compastian-brand-assets`. File `.env`, `CREDENTIALS.local.md`, prompt internal, dan folder `scratch/` tidak ikut masuk Git karena sudah diblokir di `.gitignore`.

---

## Arsitektur Ekosistem

```mermaid
flowchart TB
    subgraph Clients["Frontend & Web Perusahaan"]
        WP["Company Profile (WordPress :8082)"]
        MF["Marketfront (Next.js 16 :3000)"]
        CMD["Command Dashboard (React 19 :5173)"]
    end

    subgraph Core["API Polyglot & Web Console"]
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

    subgraph Data["Database & Infra Open-Source"]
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

## Daftar 11 Repository Publik

| # | Repository | Stack & Port | Rilis Terbaru | Tampilan / Console |
| :-: | :--- | :--- | :---: | :---: |
| 1 | [`company-profile-wordpress-mysql`](https://github.com/danu-septi-adi/company-profile-wordpress-mysql) | WordPress + MySQL (`:8082`) | `v0.1.3` | Dwibahasa `ID/EN`, burger mobile, 4 viewport |
| 2 | [`customer-portal-nextjs-ts`](https://github.com/danu-septi-adi/customer-portal-nextjs-ts) | Next.js 16 Turbopack (`:3000`) | `v0.2.7` | 10 toko, 200 produk, auth, chat auto-role |
| 3 | [`admin-dashboard-react-ts`](https://github.com/danu-septi-adi/admin-dashboard-react-ts) | React 19 + Vite (`:5173`) | `v0.1.6` | KPI AI, tabel pagination, Super Global Admin |
| 4 | [`product-catalog-nestjs-mongodb`](https://github.com/danu-septi-adi/product-catalog-nestjs-mongodb) | NestJS + MongoDB (`:8201`) | `v0.2.7` | RBAC, isolasi toko `403`, console branded |
| 5 | [`ai-analytics-fastapi-clickhouse-redis`](https://github.com/danu-septi-adi/ai-analytics-fastapi-clickhouse-redis) | FastAPI + ClickHouse (`:8404`) | `v0.2.3` | Swagger, ReDoc, IP Allowlist, API Keys |
| 6 | [`integration-search-go-gin-elasticsearch-redis`](https://github.com/danu-septi-adi/integration-search-go-gin-elasticsearch-redis) | Go Gin (`:8501/:8502/:8503`) | `v0.1.2` | Tester Search DSL, Webhook DLQ, antrean event |
| 7 | [`reporting-api-aspnet-core-postgresql`](https://github.com/danu-septi-adi/reporting-api-aspnet-core-postgresql) | ASP.NET Core 10 (`:8701`) | `v0.1.2` | KPI revenue, tabel laporan, ekspor CSV |
| 8 | [`erp-core-laravel-postgresql-mysql`](https://github.com/danu-septi-adi/erp-core-laravel-postgresql-mysql) | 5× Laravel 12 (`:8101–8105`) | `v0.1.0` | Identity, Org, HR, CRM, Admin |
| 9 | [`commerce-engine-springboot-postgresql-mysql`](https://github.com/danu-septi-adi/commerce-engine-springboot-postgresql-mysql) | 3× Spring Boot 21 (`:8301–8303`) | `v0.1.0` | Order, Inventory, Billing (Saga) |
| 10 | [`event-realtime-rust-tokio-redis-clickhouse`](https://github.com/danu-septi-adi/event-realtime-rust-tokio-redis-clickhouse) | Rust Tokio Axum (`:8601–8602`) | `v0.1.0` | Pemroses event & broadcast realtime |
| 11 | [`platform-infra-docker-kong-rabbitmq`](https://github.com/danu-septi-adi/platform-infra-docker-kong-rabbitmq) | Docker, Kong, RabbitMQ, Prom | `v0.1.0` | Gateway, SQL awal, ADR, template CI |

---

## Panduan Setup

### Opsi A — Dengan Docker (All-in-One)

**Kebutuhan:** Docker Desktop / Docker Engine + Compose v2.

```bash
# 1. Clone repo orkestrasi ini
git clone https://github.com/danu-septi-adi/compastian-ecosystem.git
cd compastian-ecosystem

# 2. Clone semua 11 repo publik
# Windows (PowerShell):
.\clone-all.ps1
# Linux / macOS:
chmod +x clone-all.sh && ./clone-all.sh

# 3. Siapkan file environment
cp .env.example .env

# 4. Buat network Docker bersama (cukup sekali)
docker network create compastian_mesh

# 5. Jalankan ekosistem sesuai profil yang dibutuhkan
docker compose -f docker-compose.ecosystem.yml --profile core --profile data-polyglot up -d --build

# 6. Matikan semua container
docker compose -f docker-compose.ecosystem.yml down
```

### Opsi B — Tanpa Docker (Mode Lokal Native)

Service inti otomatis memakai fallback (`memory-fallback` / `analytics-snapshot`) kalau database eksternal sedang mati.

**Kebutuhan:** Node.js `20+`, Python `3.12+`, Go `1.22+`, .NET `10 SDK`.

```powershell
# 1. Clone semua 11 repo terlebih dahulu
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

## Akun Demo (Password Semua Akun: `demo1234`)

| Role | Email | Akses Platform | Catatan |
| :--- | :--- | :--- | :--- |
| **Super Global Admin** | `superadmin@compastian.com` | `*` *(Semua Platform)* | Kelola seluruh akun tim & izin akses di Command Dashboard |
| **Team Ops Compastian** | `team@compastian.com` | `marketfront`, `command_dashboard`, `catalog_api`, `analytics_api` | Boleh ubah Settings, ditolak akses `/admin/users` (`403`) |
| **Seller Official** | `seller@compastian.com` | `marketfront` | Pemilik `Compastian Official` (`store-official`) |
| **Seller Mitra** | `raka@nusantara.id` | `marketfront` | Pemilik `Nusantara Web Studio` (`store-nusantara-web`) |
| **Buyer Demo** | `buyer@compastian.com` | `marketfront` | Pembeli umum (ditolak login ke `command_dashboard` `403`) |

> **Ringkasan Keamanan:** Hash password memakai `crypto.scryptSync` + salt acak per akun + `timingSafeEqual`, token bertanda tangan HMAC-SHA256, isolasi toko lintas-tenant (`HTTP 403`), chat auto-role dari server (tanpa option manual yang bisa dipalsukan), filter URL `safeHref`, serta IP Allowlist & API Keys di FastAPI.

---

## Kenapa Memakai Docker Compose, Bukan Kubernetes?
Untuk pengembangan lokal di laptop dan deploy di satu VPS, Docker Compose jauh lebih ringan. Kubernetes baru sepadan saat aplikasi sudah disebar ke banyak server karena control plane-nya sendiri memakan tambahan RAM 2–4 GB. Ketika trafik sudah membutuhkan multi-node, Dockerfile dan kontrak Compose yang ada di ekosistem ini tinggal dipetakan ke `Deployment`, `Service`, dan `Ingress`.

## Lisensi

Dirilis di bawah **[MIT License](./LICENSE)** © 2026 **Danu Septi Adi (Compastian Group)**.
