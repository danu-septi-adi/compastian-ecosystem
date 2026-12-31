# Compastian Group — Marketplace & AI Analytics Ecosystem Blueprint

> Ringkasan arsitektur operasional **Marketplace Ecosystem + AI Analytics** sesuai struktur folder aktual di `c:\project\complex\`.
> Untuk elaborasi teknis mendalam (Mermaid diagrams, Saga, STRIDE, OpenAPI/AsyncAPI, RPO/RTO), lihat [Compastian_Group_Blueprint_Final.md](./Compastian_Group_Blueprint_Final.md).

## 1. Tujuan Produk
Membangun **ekosistem Marketplace multi-modul** yang dilengkapi **AI Analytics** secara *end-to-end*, disusun **per framework** (`<namafitur>-<framework>-<db>`) agar siap di-push sebagai **11 repository GitHub terpisah** untuk portofolio & evaluasi HRD, menggunakan **100% database dan tools gratis / open-source**.

### Alur Bisnis Marketplace + AI
1. **Akuisisi & Brand:** `WordPress` (SEO Rank Math + Elementor, blog, seller onboarding, careers) → `Go Gin Integration API`.
2. **Storefront & Pencarian:** `Next.js` → `Kong` → `Go Search API` (**Elasticsearch**) + `NestJS Catalog` (**MongoDB**).
3. **Transaksi Inti:** Checkout → `Spring Boot` (`Order` → `Inventory` → `Billing`, **PostgreSQL & MySQL**) + `Laravel` (`Identity` buyer/seller, `CRM`, `Admin`).
4. **Event Streaming & Realtime:** Transaksi & *clickstream* → `RabbitMQ` → `Rust Event Processor` → **ClickHouse** + live status ke `Next.js`/`React` via `Rust Realtime Engine` (WebSocket).
5. **AI Analytics & Reporting:** `FastAPI` membaca **ClickHouse** untuk **prediksi permintaan, rekomendasi produk, deteksi anomali/fraud, dan ringkasan penjualan AI**, sementara `ASP.NET Core` menghasilkan laporan eksekutif/settlement PDF & CSV.

## 2. Peta 11 Repository & 6 Database (100% Gratis / Open Source)

| # | Repository Folder | Framework / Stack | Port Service | Database / Store | Engine Dev |
|---|---|---|---|---|---|
| 1 | `company-profile-wordpress-mysql` | WordPress (PHP) + MU-Plugin HMAC | `80` / `8082` | **MySQL** (`wp_cms_db`) | Laragon / Docker |
| 2 | `admin-dashboard-react-ts` | React + Vite + TypeScript | `5173` | *(API via Kong)* | Node.js |
| 3 | `customer-portal-nextjs-ts` | Next.js + TypeScript + Tailwind | `3000` | *(API via Kong)* | Node.js |
| 4 | `erp-core-laravel-postgresql-mysql` | PHP 8.2 / **Laravel 12** | `8101–8105` | **PostgreSQL** (`identity`, `org`, `crm`, `admin`) & **MySQL** (`hr`) | Docker + Laragon |
| 5 | `product-catalog-nestjs-mongodb` | TypeScript / **NestJS** | `8201` | **MongoDB** (`catalog_db`) | Docker |
| 6 | `commerce-engine-springboot-postgresql-mysql` | Java 21 / **Spring Boot** | `8301–8303` | **PostgreSQL** (`order`, `inventory`) & **MySQL** (`billing`) | Docker + Laragon |
| 7 | `reporting-api-aspnet-core-postgresql` | C# / **ASP.NET Core 10** | `8701` | **PostgreSQL** (`reporting_db`) | Docker (`:5432`) |
| 8 | `ai-analytics-fastapi-clickhouse-redis` | Python 3.12 / **FastAPI** | `8401–8404` | **ClickHouse** (`analytics_wh`) & **Redis** | Docker + Laragon |
| 9 | `integration-search-go-gin-elasticsearch-redis` | Go 1.27 / **Gin** | `8501–8503` | **Elasticsearch** & **Redis** | Docker + Laragon |
| 10 | `event-realtime-rust-tokio-redis-clickhouse` | Rust / **Tokio + Axum** | `8601–8602` | **Redis** & **ClickHouse** (+ RabbitMQ) | Docker + Laragon |
| 11 | `platform-infra-docker-kong-rabbitmq` | Docker, Traefik, Kong, RabbitMQ, Keycloak, Prometheus, Grafana, Loki | `80`, `8000`, `5672`, `8081`, `9090`, `3001`, `3100` | **Semua 6 DB Open-Source** (Compose Profiles) | Docker |

## 3. Arsitektur Alur Data Singkat

```text
Browser / External
  -> Traefik (:80/:443 TLS)
  -> Kong API Gateway (:8000, X-Correlation-ID, Auth, Rate Limit)
  -> 19 Microservices (Laravel / NestJS / Spring Boot / ASP.NET Core / FastAPI / Go Gin / Rust Tokio)
  -> Source of Truth DBs: PostgreSQL | MySQL | MongoDB
  -> Event Bus: RabbitMQ (topic / retry TTL / DLX)
  -> Derived & Cache Stores: Elasticsearch (search) | ClickHouse (OLAP) | Redis (cache/pubsub)
```

## 4. Lingkungan Development Hybrid (Laragon + Docker)
- **Dari Laragon (sudah terpasang):** MySQL 8.0 (`:3306`), Redis 5 (`:6379`).
- **Dari Docker Desktop (`platform-infra-docker-kong-rabbitmq/docker-compose.yml`):** PostgreSQL 16 (`:5432`), MongoDB 7 (`:27017`), Elasticsearch 8.15 (`:9200`), ClickHouse 24.8 (`:8123`), RabbitMQ 3.13 (`:5672`/`15672`), Kong (`:8000`), Traefik (`:80`), Keycloak (`:8081`), Prometheus/Grafana/Loki.
- **Konfigurasi `.env` lokal:** Sudah di-generate dan disinkronkan di seluruh 11 folder (semua di-ignore oleh `.gitignore`).

## 5. Prinsip Standar Portofolio HRD
1. **Satu folder = satu repo GitHub bersih** dengan `README.md` profesional (stack, port, database, cara run) dan `.gitignore` rapi.
2. **Database-per-service** — tidak ada akses tabel lintas service.
3. **Health check wajib** (`/health/live`, `/health/ready`) di setiap service.
4. **Zero secret in Git** — hanya `.env.example` yang di-commit.
