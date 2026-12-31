# COMPASTIAN GROUP — FINAL ARCHITECTURE BLUEPRINT

> **Unified Digital Enterprise Ecosystem**
> Single Company • Integrated WordPress • Hybrid Repository • Polyglot Microservices • Polyglot Persistence

| Atribut Dokumen | Nilai |
|---|---|
| **Versi** | `1.0` (Elaboration Edition) |
| **Tanggal** | 30 Desember 2026 |
| **Status** | Baseline Arsitektur Resmi |
| **Model Organisasi** | Single Company (Non-Holding, Non-Subsidiary) |
| **Bahasa & Framework Backend** | PHP/Laravel, TypeScript/NestJS, Java/Spring Boot, C#/ASP.NET Core, Python/FastAPI, Go/Gin, Rust/Tokio |
| **Database Engines** | PostgreSQL, MySQL, MongoDB, Redis, Elasticsearch, ClickHouse |
| **Platform & DevOps** | Ubuntu Linux, Docker, Docker Compose, Traefik, Kong, RabbitMQ, GitHub Actions, GHCR |
| **Observability** | Prometheus, Grafana, Loki, OpenTelemetry |
| **Referensi Ringkas (PDF)** | [Compastian_Group_Blueprint_Final.pdf](file:///c:/project/complex/Compastian_Group_Blueprint_Final.pdf) |

---

## Ringkasan Keputusan Arsitektur

| Keputusan Arsitektur | Ketetapan Final | Rasionalisasi Singkat |
|---|---|---|
| **Struktur Organisasi** | Single company; seluruh departemen berada dalam satu organisasi. | Menghindari kompleksitas multi-entity/multi-holding pada identity, billing, dan tata kelola data. |
| **Corporate Website** | WordPress sebagai CMS independen yang terintegrasi melalui API ke HR, CRM, Catalog, dan Identity. | Cepat untuk tim editorial/PR tanpa membebani service transaksi inti; integrasi tetap terisolasi lewat API. |
| **Repository** | Hybrid: monorepo sebagai sumber integrasi/kontrak & repository terpisah untuk deployment independen. | Menjaga konsistensi kontrak lintas domain sekaligus memungkinkan siklus rilis terpisah saat tim/service matang. |
| **Backend Polyglot** | Laravel, NestJS, Spring Boot, ASP.NET Core, FastAPI, Go Gin, dan Rust/Tokio. | Setiap runtime dipilih berdasarkan karakteristik workload (CRUD/ERP, transaksi ACID, reporting/dokumen enterprise, AI/ML, I/O gateway, realtime/event). |
| **Polyglot Database** | PostgreSQL, MySQL, MongoDB, Redis, Elasticsearch, dan ClickHouse. | Database-per-service yang sesuai pola akses data; data analitik dan pencarian diperlakukan sebagai data turunan. |
| **Infrastruktur** | Linux, Docker, Kong, Traefik, RabbitMQ, GitHub Actions, GHCR. | Portabel, terotomatisasi, dan dapat dimulai ringan via Docker Compose Profiles sebelum ekspansi ke Kubernetes. |
| **Kualitas & Keamanan** | Automated testing berjenjang, OIDC terpusat, security scanning, monitoring, logging, tracing. | Memastikan seluruh ekosistem dapat dioperasikan, diaudit, dan di-debug secara menyeluruh. |

> **Prinsip Utama:** Semua teknologi dipertahankan dalam target blueprint, tetapi implementasinya **bertahap**. Setiap teknologi wajib memiliki tanggung jawab dan *workload* yang nyata—bukan ditambahkan hanya untuk memenuhi daftar teknologi.

---

## Daftar Isi

1. [Visi, Ruang Lingkup & Struktur Organisasi Digital](#1-visi-ruang-lingkup--struktur-organisasi-digital)
2. [Arsitektur Teknologi Final & Katalog 19 Microservices](#2-arsitektur-teknologi-final--katalog-19-microservices)
3. [Polyglot Database Architecture & Data Governance](#3-polyglot-database-architecture--data-governance)
4. [Komunikasi Antarservice, Event-Driven Architecture & Workflows](#4-komunikasi-antarservice-event-driven-architecture--workflows)
5. [Integrasi WordPress sebagai Corporate Platform Resmi](#5-integrasi-wordpress-sebagai-corporate-platform-resmi)
6. [Arsitektur Hybrid Repository & Tata Kelola Kontrak](#6-arsitektur-hybrid-repository--tata-kelola-kontrak)
7. [Infrastruktur Deployment, Jaringan & DevOps](#7-infrastruktur-deployment-jaringan--devops)
8. [Testing Strategy & Security Architecture (Defense in Depth)](#8-testing-strategy--security-architecture-defense-in-depth)
9. [Roadmap Implementasi 12 Fase](#9-roadmap-implementasi-12-fase)
10. [Definition of Done (DoD) Production Readiness](#10-definition-of-done-dod-production-readiness)
11. [Manajemen Risiko, Trade-off & Pengendalian](#11-manajemen-risiko-trade-off--pengendalian)
12. [Milestone Pertama — Compastian Core Foundation](#12-milestone-pertama--compastian-core-foundation)

---

## 1. Visi, Ruang Lingkup & Struktur Organisasi Digital

Compastian Group dirancang sebagai **satu perusahaan teknologi** (*single company*) dengan seluruh departemen yang terhubung melalui ekosistem digital terpadu. Tidak ada struktur *holding* maupun anak perusahaan pada blueprint ini. Seluruh unit menggunakan:

- **Satu sumber identitas** (OIDC + Identity Domain).
- **Satu kebijakan akses & audit** (RBAC + resource-level policy).
- **Satu standar kontrak API & event** (OpenAPI + AsyncAPI / JSON Schema).
- **Satu pipeline observability & release governance**.

### 1.1 Ruang Lingkup Bisnis & Sistem (10 Domain)

| No. | Domain Bisnis | Tujuan Sistem | Service / Aplikasi Utama |
|---|---|---|---|
| 1 | **Corporate Website & PR** | Profil perusahaan, berita, layanan, karier, dan kanal publik. | WordPress CMS, Go Integration API |
| 2 | **Enterprise Resource Planning (ERP)** | Struktur organisasi, persetujuan, operasional internal, dan administrasi. | Organization, Administration, React Admin Dashboard |
| 3 | **Customer Relationship Management (CRM)** | Manajemen *lead*, pelanggan, *sales pipeline*, dan *partnership inquiry*. | CRM Service, Go Integration API |
| 4 | **Human Resource Management (HRM)** | Rekrutmen, data karyawan, absensi, dan pengembangan SDM. | HR Service, WordPress Careers |
| 5 | **E-Commerce & Product Management** | Katalog produk, metadata fleksibel, harga publik, dan portal pelanggan. | Product Catalog (NestJS), Next.js Customer Portal |
| 6 | **Order, Inventory & Warehouse** | Siklus pesanan, *checkout*, reservasi stok, dan manajemen gudang. | Order Service, Inventory Service |
| 7 | **Billing & Finance** | Pembuatan invoice, siklus tagihan, dan pelacakan status pembayaran. | Billing & Finance Service |
| 8 | **AI, ML & Business Intelligence** | Inferensi model, prediksi, rekomendasi, dan dashboard analitik. | AI Inference, ML, Analytics, ClickHouse |
| 9 | **Marketing & Sales Automation** | Otomatisasi alur kerja, *campaign trigger*, dan notifikasi pintar. | Automation Service, CRM, Webhook, RabbitMQ |
| 10 | **Internal Administration & DevOps** | Observability, CI/CD, manajemen secret, keamanan, dan *runbook*. | GitHub Actions, GHCR, Prometheus/Grafana/Loki/OTel |

### 1.2 Matriks Departemen & Kepemilikan Sistem

| Departemen | Tanggung Jawab Bisnis | Tanggung Jawab Sistem & Artefak |
|---|---|---|
| **Executive Management** | Kebijakan perusahaan, persetujuan strategis, KPI, dan *overview* operasional. | Konsumen dashboard eksekutif (Analytics & Admin Dashboard), *approval* rilis produksi strategis. |
| **Technology & Engineering** | *Software engineering*, platform, infrastruktur, R&D, dan *release*. | 18 microservices, monorepo/multi-repo, Docker, Kong/Traefik, CI/CD, OpenAPI/AsyncAPI. |
| **Business & Operations** | ERP, CRM, order, inventory, billing, dan proses bisnis harian. | Validasi aturan bisnis domain commerce & ERP, rekonsiliasi order/invoice. |
| **Marketing & Sales** | *Campaign*, *lead generation*, akuisisi pelanggan, dan *partnership*. | Konten publik WordPress (Services, Products, News), CRM pipeline, tracking konversi. |
| **Human Resources** | Rekrutmen, data karyawan, absensi, dan pengembangan SDM. | Lowongan di WordPress Careers, pipeline kandidat di HR Service. |
| **AI & Data** | *Machine learning*, otomasi, analitik, dan tata kelola data. | Model lifecycle, ClickHouse warehouse, Elasticsearch index quality, data classification. |
| **Security & Compliance** | Identitas, kontrol akses, audit, manajemen risiko, dan kebijakan keamanan. | Keycloak/OIDC, RBAC, audit logs, OWASP ZAP, *vulnerability scanning*, *restore drills*. |

### 1.3 Bounded Context Map

```mermaid
flowchart LR
    subgraph Public["Public & Customer Channels"]
        WP["WordPress CMS"]
        PORTAL["Next.js Customer Portal"]
        EXT["External Providers / Webhooks"]
    end

    subgraph InternalUI["Internal Channel"]
        ADMIN["React Admin Dashboard"]
    end

    subgraph Edge["Edge & Gateway Layer"]
        TRAEFIK["Traefik (TLS & Domain Routing)"]
        KONG["Kong (API Policy & Rate Limit)"]
    end

    subgraph Core["Enterprise Core Context (Laravel)"]
        ID["Identity"]
        ORG["Organization"]
        HR["HR Management"]
        CRM["CRM"]
        ADM["Administration"]
    end

    subgraph Commerce["Commerce Context (NestJS + Spring Boot)"]
        CAT["Product Catalog"]
        ORD["Order Management"]
        INV["Inventory Management"]
        BIL["Billing & Finance"]
    end

    subgraph Integration["Integration & Query Context (Go Gin)"]
        INT["External Integration"]
        WH["Webhook Management"]
        SRC["Search API"]
    end

    subgraph Streaming["Async & Realtime Context (Rust Tokio)"]
        EVT["Event Processor"]
        RT["Realtime Engine"]
    end

    subgraph Intelligence["AI & Data Context (Python FastAPI)"]
        AI["AI Inference"]
        ML["Machine Learning"]
        AUTO["Automation"]
        ANA["Analytics"]
    end

    WP --> TRAEFIK
    PORTAL --> TRAEFIK
    ADMIN --> TRAEFIK
    EXT --> TRAEFIK
    TRAEFIK --> KONG

    KONG --> Core
    KONG --> Commerce
    KONG --> Integration
    KONG --> Intelligence
    KONG --> RT

    Core --> EVT
    Commerce --> EVT
    Integration --> Core
    EVT --> Intelligence
    EVT --> SRC
    EVT --> RT
```

---

## 2. Arsitektur Teknologi Final & Katalog 19 Microservices

Arsitektur menggunakan **domain-driven microservices**. Pembagian bahasa dan *framework* tidak dilakukan secara acak, melainkan berdasarkan kecocokan ekosistem, profil konkurensi, dan kebutuhan transaksi setiap domain.

### 2.1 Frontend & Corporate Platform

| Komponen | Teknologi | Peran & Tanggung Jawab | Komunikasi Keluar |
|---|---|---|---|
| **Corporate Website** | WordPress | Profil perusahaan, berita, layanan, karier, formulir publik, dan SEO korporat. | HTTP ke Go Gin Integration API (signed request), OIDC untuk akun pelanggan. |
| **Corporate Admin** | WordPress Admin | Manajemen konten editorial, jadwal publikasi, media, dan *custom post types*. | Internal WordPress MySQL DB (terisolasi). |
| **Enterprise Dashboard** | React + TypeScript | Antarmuka operasional internal berbasis *role* (HR, CRM, ERP, Executive, Finance). | REST/HTTPS melalui Kong ke Laravel Admin API & service domain; WebSocket ke Realtime Engine. |
| **Backend Admin API** | Laravel | BFF / agregasi API administrasi dan orkestrasi proses internal dashboard. | REST ke Identity, Organization, HR, CRM, Administration, Analytics. |
| **Customer Portal** | Next.js + TypeScript | Portal pelanggan, katalog produk (SSR/ISR untuk SEO), akun, keranjang, dan *checkout*. | REST/HTTPS melalui Kong ke Catalog, Order, Billing, Search API, Identity (OIDC). |
| **API Gateway** | Kong | *Routing* API terpusat, validasi JWT/OIDC, *rate limiting*, CORS, transformasi header, dan observability API. | HTTP/HTTPS internal ke seluruh backend microservices. |

### 2.2 Katalog Lengkap 19 Backend Microservices

> **Konvensi Port Internal:** Dikelompokkan berdasarkan *runtime* agar mudah dipelihara dan dihindari bentrokan pada development lokal:
> Laravel (`8101–8105`), NestJS (`8201`), Spring Boot (`8301–8303`), FastAPI (`8401–8404`), Go Gin (`8501–8503`), Rust Tokio (`8601–8602`), **ASP.NET Core (`8701`)**.

| No. | Service | Stack | Port | Database | Tanggung Jawab Inti | Domain API / Endpoint Utama | Events Published / Consumed |
|---|---|---|---|---|---|---|---|
| **1** | **Identity** | PHP / Laravel | `8101` | PostgreSQL (`identity_db`) | Domain user, profil akun, *role*, *permission*, sinkronisasi OIDC Keycloak, kebijakan akses. | `/api/v1/users`, `/api/v1/roles`, `/api/v1/permissions`, `/api/v1/me` | **Pub:** `identity.user.created`, `identity.role.updated` |
| **2** | **Organization** | PHP / Laravel | `8102` | PostgreSQL (`organization_db`) | Struktur perusahaan *single-company*, departemen, divisi, *cost center*, hierarki pelaporan. | `/api/v1/departments`, `/api/v1/teams`, `/api/v1/org-chart` | **Pub:** `org.department.updated` |
| **3** | **HR Management** | PHP / Laravel | `8103` | MySQL (`hr_db`) | Rekrutmen, pelamar dari WordPress, data karyawan, absensi, cuti, pengembangan SDM. | `/api/v1/jobs`, `/api/v1/applicants`, `/api/v1/employees`, `/api/v1/attendance` | **Pub:** `hr.applicant.submitted`, `hr.employee.hired` • **Sub:** `identity.user.created` |
| **4** | **CRM** | PHP / Laravel | `8104` | PostgreSQL (`crm_db`) | *Lead*, *customer*, *opportunity*, *sales pipeline*, *partnership inquiry*. | `/api/v1/leads`, `/api/v1/customers`, `/api/v1/deals`, `/api/v1/inquiries` | **Pub:** `crm.lead.created`, `crm.deal.won` • **Sub:** `order.completed` |
| **5** | **Administration** | PHP / Laravel | `8105` | PostgreSQL (`admin_db`)* / API | Administrasi internal, persetujuan operasional, konfigurasi sistem, log aktivitas administratif. | `/api/v1/approvals`, `/api/v1/settings`, `/api/v1/audit-views` | **Pub:** `admin.approval.decided` • **Sub:** `*` (selected audit events) |
| **6** | **Product Catalog** | TypeScript / NestJS | `8201` | MongoDB (`catalog_db`) | Manajemen katalog produk, atribut dinamis/variasi, kategori, harga dasar, status tayang. | `/api/v1/products`, `/api/v1/categories`, `/api/v1/skus` | **Pub:** `catalog.product.created`, `catalog.product.updated`, `catalog.product.archived` |
| **7** | **Order Management** | Java / Spring Boot | `8301` | PostgreSQL (`order_db`) | Siklus hidup pesanan (*cart → pending → paid → fulfilled → cancelled*), orkestrasi Saga *checkout*. | `/api/v1/orders`, `/api/v1/checkouts`, `/api/v1/orders/{id}/cancel` | **Pub:** `order.created`, `order.confirmed`, `order.cancelled` • **Sub:** `inventory.reserved`, `billing.payment.succeeded`, `billing.payment.failed` |
| **8** | **Inventory Management** | Java / Spring Boot | `8302` | PostgreSQL (`inventory_db`) | Stok per gudang, reservasi/pelepasan stok (*optimistic/pessimistic locking*), pergerakan barang. | `/api/v1/stock`, `/api/v1/warehouses`, `/api/v1/reservations` | **Pub:** `inventory.reserved`, `inventory.released`, `inventory.low_stock` • **Sub:** `order.created`, `order.cancelled` |
| **9** | **Billing & Finance** | Java / Spring Boot | `8303` | MySQL (`billing_db`) | Invoice, status pembayaran, rekonsiliasi *idempotent*, *refund*, *credit note*. | `/api/v1/invoices`, `/api/v1/payments`, `/api/v1/refunds` | **Pub:** `billing.invoice.issued`, `billing.payment.succeeded`, `billing.payment.failed` • **Sub:** `order.created`, `webhook.payment.received` |
| **10** | **AI Inference** | Python / FastAPI | `8401` | Redis (cache) / Model Store | *Serving* model AI (NLP/CV/LLM adapter), klasifikasi tiket/CV pelamar, ringkasan dokumen. | `/api/v1/ai/infer`, `/api/v1/ai/models` | **Pub:** `ai.inference.completed` • **Sub:** `hr.applicant.submitted` |
| **11** | **Machine Learning** | Python / FastAPI | `8402` | ClickHouse (read) / Model Store | Prediksi permintaan, *scoring lead*, rekomendasi produk, evaluasi & *versioning* model. | `/api/v1/ml/recommend`, `/api/v1/ml/predict/demand`, `/api/v1/ml/lead-score` | **Pub:** `ml.prediction.generated` • **Sub:** `order.confirmed`, `crm.lead.created` |
| **12** | **Automation** | Python / FastAPI | `8403` | PostgreSQL (`automation_db`)* / Redis | Orkestrasi *workflow* latar belakang, *follow-up lead*, jadwal tugas bisnis, notifikasi multi-kanal. | `/api/v1/workflows`, `/api/v1/jobs/trigger` | **Pub:** `automation.task.completed` • **Sub:** `hr.applicant.submitted`, `crm.lead.created`, `inventory.low_stock` |
| **13** | **Analytics** | Python / FastAPI | `8404` | ClickHouse (`analytics_wh`) | API *Business Intelligence*, agregasi penjualan, KPI eksekutif, analitik konten WordPress. | `/api/v1/analytics/sales`, `/api/v1/analytics/kpi`, `/api/v1/analytics/content` | **Sub:** (data dibaca dari ClickHouse yang diisi Event Processor) |
| **14** | **External Integration** | Go / Gin | `8501` | Redis (rate/cache) | *Adapter* tunggal ke provider eksternal (WordPress ingress, payment gateway, email/SMS, logistik). | `/api/v1/integrations/wordpress/careers`, `/api/v1/integrations/wordpress/contact`, `/api/v1/integrations/payments` | **Pub:** `integration.wordpress.submitted` |
| **15** | **Webhook Management** | Go / Gin | `8502` | Redis / PostgreSQL (`webhook_db`)* | Penerimaan webhook eksternal, verifikasi HMAC signature, *replay protection*, pengiriman *outbound webhook* & retry. | `/api/v1/webhooks/ingress/{provider}`, `/api/v1/webhooks/subscriptions` | **Pub:** `webhook.payment.received`, `webhook.provider.event` |
| **16** | **Search API** | Go / Gin | `8503` | Elasticsearch (`search_idx`) | Orkestrasi pencarian *full-text*, *faceting*, filter, *autocomplete*, dan query performa tinggi. | `/api/v1/search/products`, `/api/v1/search/content`, `/api/v1/search/suggest` | **Sub:** (index disinkronkan dari event catalog/WP) |
| **17** | **Event Processor** | Rust / Tokio | `8601` | ClickHouse / Elasticsearch (sink) | Konsumen RabbitMQ *high-throughput*, deduplikasi, validasi skema, *backpressure*, transformasi event ke ClickHouse & Elasticsearch. | `/health/live`, `/health/ready`, `/metrics` | **Sub:** `#` (topic bindings terkonfigurasi) • **Pub:** `event.dlq.alert` |
| **18** | **Realtime Engine** | Rust / Tokio | `8602` | Redis (Pub/Sub fanout) | Distribusi notifikasi *realtime*, *live order status*, *live dashboard metrics* via WebSocket/SSE. | `wss://.../ws`, `/api/v1/realtime/health`, `/metrics` | **Sub:** `order.*`, `inventory.low_stock`, `admin.approval.decided` |
| **19** | **Reporting & Document API** | C# / ASP.NET Core 10 | `8701` | PostgreSQL (`reporting_db`) | Generasi laporan eksekutif, ekspor dokumen PDF/CSV, laporan kepatuhan & audit. | `/api/v1/reporting/reports/summary`, `/health/live`, `/health/ready`, `/openapi/v1.json` | **Sub:** `order.confirmed`, `billing.invoice.issued`, `admin.approval.decided` |

> *Catatan Skema Opsional:* Pada fase awal, Administration, Automation, dan Webhook Management dapat memakai schema terpisah di PostgreSQL yang sama (tetap terisolasi per *database user/schema*, tanpa lintas akses tabel) sebelum dipisah ke instance sendiri bila *throughput* menuntutnya.

### 2.3 Rasionalisasi Batas Teknologi

| Stack | Kapan DIGUNAKAN | Kapan JANGAN DIGUNAKAN |
|---|---|---|
| **PHP / Laravel** | Domain administrasi perusahaan, CRUD kompleks, HR, CRM, RBAC domain, BFF dashboard. | Pemrosesan *streaming* jutaan event/detik atau komputasi numerik/ML. |
| **TypeScript / NestJS** | Product Catalog API (berbagi tipe/validasi TS dengan Next.js/React). *(Catatan: Next.js tetap khusus frontend).* | Transaksi ledger keuangan/stok dengan kebutuhan *strict concurrency* JVM. |
| **Java / Spring Boot** | Transaksi bisnis inti (Order, Inventory, Billing) yang membutuhkan ACID, *locking*, konsistensi tinggi, dan maturitas *enterprise*. | *Glue script* ringan atau layanan AI/ML. |
| **Python / FastAPI** | AI inference, *machine learning*, rekomendasi, otomasi, dan Analytics API. | *High-concurrency* WebSocket gateway atau proxy webhook mentah. |
| **Go / Gin** | Integrasi eksternal, ingress/delivery webhook, Search API (latensi rendah, *binary* kecil, konkurensi *goroutine*). | Konten CMS editorial atau logika ERP berat. |
| **Rust / Tokio** | *Event processing* asinkron, deduplikasi, dan *realtime WebSocket engine* dengan kebutuhan memori/latensi yang **terukur**. | Memindahkan CRUD sederhana ke Rust hanya demi penggunaan bahasa. |
| **C# / ASP.NET Core** | Reporting & document generation API enterprise, integrasi ekspor kepatuhan/audit, performa tinggi lintas platform. | Memilih Blazor untuk API backend (gunakan ASP.NET Core Web API; Blazor hanya opsional jika butuh UI internal berbasis .NET). |
| **WordPress** | Manajemen konten publik, berita, karier, halaman korporat, dan SEO editorial. | Menyimpan data transaksi pesanan, karyawan, atau autentikasi inti perusahaan. |

---

## 3. Polyglot Database Architecture & Data Governance

Enam teknologi database dipertahankan. Prinsip mutlaknya adalah **Database-per-Service** (isolasi kepemilikan data). Tidak ada *cross-service SQL JOIN* ataupun penulisan langsung ke tabel milik service lain.

### 3.1 Profil & Peran 6 Database Engines

| Database | Kategori | Pola Workload Utama | Fitur Kunci yang Dimanfaatkan | Catatan Operasional Produksi |
|---|---|---|---|---|
| **PostgreSQL** | Relational (ACID) | OLTP transaksional ketat, relasi kompleks. | Row-level locking, JSONB, partial index, transactional outbox. | Gunakan PgBouncer untuk pooling; aktifkan WAL archiving / PITR. |
| **MySQL** | Relational (ACID) | OLTP terstruktur & kompatibilitas CMS. | InnoDB ACID, ekosistem WordPress/Laravel/Billing yang matang. | Pisahkan instance/credential antara WordPress CMS DB dan Billing/HR DB. |
| **MongoDB** | Document Store | Skema produk yang dinamis & bervariasi antar kategori. | Dokumen bersarang, *flexible attributes*, indexing pada field SKU & kategori. | Terapkan JSON Schema Validation di koleksi agar integritas atribut terjaga. |
| **Redis** | In-Memory Store | Cache, *ephemeral state*, *rate limiting*, WebSocket fan-out. | TTL otomatis, Atomic ops (`INCR`, Lua script), Pub/Sub. | Konfigurasi AOF/RDB sesuai kebutuhan; **bukan** satu-satunya penyimpan transaksi penting. |
| **Elasticsearch** | Search Engine | *Full-text search*, filter *faceted*, *ranking*, *fuzzy matching*. | Inverted index, analyzers bahasa Indonesia/Inggris, aggregations. | Data **turunan** (*derived*); harus dapat di-*rebuild* penuh dari Catalog/WP. |
| **ClickHouse** | Columnar OLAP | Event history volume besar, agregasi penjualan, BI *time-series*. | MergeTree engine, kompresi tinggi, query agregasi sub-detik. | Data **turunan** (*derived*); *insert* secara *batch* via Rust Event Processor. |

### 3.2 Database Ownership Matrix

| Pemilik (Service) | Database Engine | Nama Database / Store | Tipe Data | Mode Akses Lintas Service |
|---|---|---|---|---|
| Identity | PostgreSQL | `identity_db` | Source of Truth | REST API / Events |
| Organization | PostgreSQL | `organization_db` | Source of Truth | REST API / Events |
| HR | MySQL | `hr_db` | Source of Truth | REST API / Events |
| CRM | PostgreSQL | `crm_db` | Source of Truth | REST API / Events |
| Product Catalog | MongoDB | `catalog_db` | Source of Truth | REST API / Events |
| Order | PostgreSQL | `order_db` | Source of Truth | REST API / Events |
| Inventory | PostgreSQL | `inventory_db` | Source of Truth | REST API / Events |
| Billing | MySQL | `billing_db` | Source of Truth | REST API / Events |
| WordPress | MySQL | `wp_cms_db` | Source of Truth (Konten) | REST API / Go Integration |
| Search API | Elasticsearch | `compastian_search_*` | **Derived Index** | Rebuildable via Events |
| Analytics API | ClickHouse | `analytics_wh` | **Derived Warehouse** | Rebuildable via Events |
| Shared Platform | Redis | Namespaced key prefix (`{svc}:{env}:*`) | **Ephemeral / Cache** | Terisolasi per key prefix & ACL |

### 3.3 Pemisahan Source of Truth vs Derived Data

```mermaid
flowchart TB
    subgraph SoT["Source of Truth (Write Path - Transactional)"]
        PG["PostgreSQL (Identity, Org, CRM, Order, Inventory)"]
        MY["MySQL (HR, Billing, WordPress CMS)"]
        MG["MongoDB (Product Catalog)"]
    end

    subgraph Bus["Event Backbone"]
        OUT["Transactional Outbox"]
        RMQ["RabbitMQ"]
    end

    subgraph Proc["Stream Processing"]
        RUST["Rust / Tokio Event Processor"]
    end

    subgraph Derived["Derived Stores (Read-Optimized)"]
        ES["Elasticsearch (Full-Text Search Index)"]
        CH["ClickHouse (OLAP Analytics Warehouse)"]
    end

    Cache["Redis (Cache / Ephemeral State)"]

    PG --> OUT
    MY --> OUT
    MG --> OUT
    OUT --> RMQ
    RMQ --> RUST
    RUST --> ES
    RUST --> CH
    PG -.->|"Read-through Cache"| Cache
    MG -.->|"Read-through Cache"| Cache
```

### 3.4 Aturan Data Ownership, Klasifikasi & Disaster Recovery

**Aturan Wajib:**
1. Service **hanya boleh menulis** ke database yang menjadi tanggung jawabnya.
2. Service lain **dilarang** mengakses tabel internal service secara langsung (termasuk *read-only* langsung tanpa kontrak API).
3. Setiap database wajib memiliki **migration versioned** (strategi *expand-and-contract* agar *zero-downtime*).
4. Setiap service menggunakan **credential database unik** dengan hak akses *least privilege* (bukan `root`/`postgres`).
5. Data turunan (Elasticsearch & ClickHouse) wajib memiliki **script/pipeline replay** untuk pemulihan total.

**Klasifikasi Data & Kebijakan Backup (RPO / RTO):**

| Tier Klasifikasi | Contoh Data | Enkripsi | Target RPO | Target RTO | Frekuensi Backup & Retensi |
|---|---|---|---|---|---|
| **Restricted / PII** | Identity, HR pelamar/karyawan, data finansial Billing | AES-256 *at-rest* + TLS *in-transit* | ≤ 5 menit | ≤ 30 menit | Incremental/WAL kontinu + snapshot harian (retensi 30–90 hari sesuai regulasi). |
| **Confidential** | Order, Inventory, CRM leads/deals | AES-256 *at-rest* + TLS *in-transit* | ≤ 15 menit | ≤ 1 jam | WAL/Binlog + snapshot harian (retensi 30 hari). |
| **Internal** | Catalog metadata, konfigurasi, WordPress draft | Enkripsi volume/backup | ≤ 1 jam | ≤ 2 jam | Snapshot harian (retensi 14–30 hari). |
| **Derived / Ephemeral** | Elasticsearch, ClickHouse, Redis | Enkripsi volume | ≤ 24 jam (atau *rebuild*) | ≤ 4 jam | Snapshot periodik ClickHouse; Elasticsearch & Redis dapat di-*rebuild*. |

> **Wajib:** Backup tanpa **restore drill** dianggap tidak ada. Uji pemulihan (*restore*) minimal dilakukan sekali per kuartal dan pada Fase 11 sebelum produksi.

---

## 4. Komunikasi Antarservice, Event-Driven Architecture & Workflows

### 4.1 Mekanisme Komunikasi

| Mekanisme | Teknologi | Kapan Digunakan | Catatan Kontrak |
|---|---|---|---|
| **Synchronous API** | REST / HTTP/1.1–2 (JSON) | *Request-response* yang membutuhkan hasil seketika (cek detail, query). | Wajib didokumentasikan dengan **OpenAPI 3.1**. |
| **API Gateway** | Kong | *Routing* API, auth enforcement, *rate limit*, CORS, request ID injection. | Satu titik masuk untuk seluruh traffic API. |
| **Reverse Proxy** | Traefik | *Domain routing* (`*.compastian.com`) dan terminasi TLS otomatis (Let's Encrypt). | Tidak melakukan logika bisnis API. |
| **Asynchronous Messaging** | RabbitMQ | Distribusi *domain event*, orkestrasi *background job*, pemisahan beban (*decoupling*). | Wajib didokumentasikan dengan **AsyncAPI 3.0 / JSON Schema**. |
| **Caching & Pub/Sub** | Redis | Cache respon mahal, *idempotency store* sementara, *fan-out* WebSocket. | Wajib memiliki TTL eksplisit. |
| **Webhook Ingress/Egress** | Go Gin | Integrasi dengan provider eksternal dan WordPress. | Wajib signature HMAC-SHA256 & replay check. |
| **Event Processing** | Rust / Tokio | *Batching*, deduplikasi, konsumsi paralel *high-throughput* ke OLAP/Search. | Wajib *graceful shutdown* & *backpressure*. |

### 4.2 Topologi RabbitMQ & Standar Event Envelope

**Konvensi Penamaan RabbitMQ:**
- **Exchange Utama:** `compastian.events` (tipe `topic`, `durable: true`)
- **Retry Exchange:** `compastian.events.retry` (dengan TTL bertingkat: `10s`, `60s`, `300s`)
- **Dead Letter Exchange (DLX):** `compastian.events.dlx` → queue `compastian.dlq.{service}`
- **Routing Key:** `<domain>.<entity>.<action>.v<major>` (contoh: `order.checkout.created.v1`, `hr.applicant.submitted.v1`)
- **Queue Naming:** `<consumer-service>.<domain>.<purpose>` (contoh: `rust-event-processor.analytics.ingest`)

**Standar Event Envelope (JSON Schema):**

```json
{
  "event_id": "01JGQ9K2M3N4P5Q6R7S8T9V0W1",
  "event_type": "order.checkout.created.v1",
  "source": "order-service",
  "occurred_at": "2026-12-30T13:05:12.482Z",
  "correlation_id": "req-8f2a9c10-4b7d-4e3f-91a2",
  "causation_id": "cmd-checkout-7741",
  "idempotency_key": "idem-ord-20261230-000192",
  "version": "1.0",
  "data": {
    "order_id": "ord_01JGQ9K2...",
    "customer_id": "cus_01JGH1A8...",
    "currency": "IDR",
    "total_amount": 1250000,
    "items": [
      { "sku": "CMP-CLD-001", "qty": 1, "unit_price": 1250000 }
    ]
  }
}
```

### 4.3 Sequence Diagram — Workflow Recruitment (WordPress → HR → AI)

```mermaid
sequenceDiagram
    autonumber
    participant User as Pelamar (Browser)
    participant WP as WordPress Careers
    participant Go as Go Gin Integration API
    participant HR as Laravel HR Service
    participant DB as MySQL (hr_db)
    participant RMQ as RabbitMQ
    participant Auto as Python Automation / AI

    User->>WP: Submit lamaran + CV
    WP->>WP: Validasi & sanitasi input
    WP->>Go: POST /api/v1/integrations/wordpress/careers (HMAC Signature + Timestamp)
    Go->>Go: Verifikasi signature, replay window, rate limit
    Go->>HR: POST /api/v1/applicants (Correlation-ID + S2S Token)
    HR->>DB: BEGIN -> INSERT applicant + INSERT outbox event -> COMMIT
    HR-->>Go: 201 Created (applicant_id)
    Go-->>WP: 201 Created
    WP-->>User: Tampilkan konfirmasi lamaran
    HR->>RMQ: Relay outbox -> publish hr.applicant.submitted.v1
    RMQ->>Auto: Consume event
    Auto->>Auto: Kirim notifikasi email & ekstraksi/scoring CV opsional
```

### 4.4 Sequence Diagram — Workflow Order, Inventory & Billing (Saga + Kompensasi)

```mermaid
sequenceDiagram
    autonumber
    participant FE as Next.js Customer Portal
    participant Kong as Kong API Gateway
    participant Ord as Java Order Service
    participant Inv as Java Inventory Service
    participant Bil as Java Billing Service
    participant RMQ as RabbitMQ
    participant Rust as Rust Event Processor
    participant CH as ClickHouse / Analytics

    FE->>Kong: POST /api/v1/checkouts (Idempotency-Key + JWT)
    Kong->>Ord: Forward request + X-Correlation-ID
    Ord->>Ord: Simpan order status PENDING + Outbox
    Ord->>Inv: Reserve stock (order_id, items)
    Inv-->>Ord: Stock RESERVED
    Ord->>Bil: Issue invoice & create payment intent
    alt Pembayaran Berhasil
        Bil-->>Ord: PAYMENT_SUCCEEDED
        Ord->>Ord: Update order status CONFIRMED + Outbox
        Ord->>RMQ: Publish order.confirmed.v1
        RMQ->>Rust: Consume, deduplicate, batch
        Rust->>CH: Insert fakta penjualan
    else Pembayaran Gagal / Timeout (Saga Compensation)
        Bil-->>Ord: PAYMENT_FAILED
        Ord->>Inv: Compensate -> Release reservation (order_id)
        Inv-->>Ord: Stock RELEASED
        Ord->>Ord: Update order status CANCELLED + Outbox
        Ord->>RMQ: Publish order.cancelled.v1
    end
```

### 4.5 Reliability & Resilience Patterns

| Pattern | Implementasi Konkret | Masalah yang Dicegah |
|---|---|---|
| **Idempotency Key** | Header `Idempotency-Key` pada endpoint `POST` mutasi (checkout, payment, webhook); disimpan di DB/Redis unik per key. | Duplikasi order/pembayaran saat *retry* jaringan. |
| **Transactional Outbox** | Tulis perubahan bisnis & event ke tabel `outbox_events` dalam satu transaksi ACID; *relay worker* mempublikasi ke RabbitMQ. | Inkonsistensi saat DB berhasil *commit* tetapi broker gagal menerima pesan. |
| **Exponential Backoff + DLQ** | Gagal konsumsi di-*retry* ke queue TTL `10s → 60s → 300s`; setelah 3x gagal dipindah ke `DLQ` + alert Prometheus. | *Poison message* memblokir seluruh queue. |
| **Correlation ID** | `X-Correlation-ID` dibuat di Traefik/Kong bila belum ada, diteruskan di seluruh HTTP header, RabbitMQ header, dan JSON log. | Sulit menelusuri satu transaksi lintas 6–10 service. |
| **Timeout & Circuit Breaker** | Batas *connect/read timeout* ketat (mis. `2s/5s`), *circuit breaker* (Resilience4j di Java, gobreaker di Go), *bounded retry*. | *Cascading failure* ketika satu service melambat. |
| **Saga Compensation** | Tidak menggunakan *distributed transaction* (2PC). Setiap langkah gagal memicu aksi kompensasi (mis. *release stock*). | Data menggantung atau stok terkunci permanen. |

---

## 5. Integrasi WordPress sebagai Corporate Platform Resmi

WordPress bukan sistem terpisah yang terputus, melainkan **kanal publik dan CMS korporat resmi** Compastian Group.

### 5.1 Struktur Halaman & Custom Post Types (CPT)

| Halaman / Fitur | Tipe di WordPress | Sumber Data |
|---|---|---|
| **Home** | Static Front Page | CMS + ringkasan dinamis layanan/produk unggulan |
| **About & Vision/Mission** | Page | CMS (dikelola tim Executive / PR) |
| **Services** | Custom Post Type (`cg_service`) | CMS |
| **Products** | Custom Post Type (`cg_product`) / Sinkronisasi API | Sinkronisasi *read-only* dari NestJS Product Catalog |
| **News & Insights** | Default Post + Category/Tag | CMS |
| **Careers** | Custom Post Type (`cg_career`) | Sinkronisasi lowongan dari Laravel HR + Form lamaran |
| **Contact & Partnership** | Page + Custom Form Handler | Mengirim payload ke Go Gin Integration API → CRM |

### 5.2 Matriks Integrasi WordPress ke Ekosistem Internal

| Fitur WordPress | Target Service | Jalur & Metode | Mekanisme Keamanan |
|---|---|---|---|
| **Recruitment Form** | Laravel HR Service | WP → Go Gin API → Laravel HR | `X-CG-Signature` (HMAC-SHA256) + `X-CG-Timestamp` + scoped key |
| **Contact Form** | Laravel CRM Service | WP → Go Gin API → Laravel CRM | HMAC-SHA256 + validasi sanitasi + anti-spam/rate limit |
| **Partnership Form** | Laravel CRM Service | WP → Go Gin API → Laravel CRM | HMAC-SHA256 + deduplikasi email/domain |
| **Product Information** | NestJS Catalog Service | WP → Kong (Cached REST `GET`) | API Key *read-only* dengan cache Redis/transient |
| **Customer Account Link** | Keycloak / Identity | Redirect OIDC / OAuth 2.0 (Authorization Code + PKCE) | Tidak menyimpan password pelanggan di WordPress |
| **News / Content Analytics** | Python Analytics API | *Event tracking* asinkron via Go Integration / Beacon | Non-PII, *rate limited*, CORS terbatas |

### 5.3 Standar Keamanan & Performa WordPress

- **Minimalisasi Plugin:** Hindari plugin pihak ketiga tidak perlu; logika integrasi API ditulis sebagai *custom MU-plugin* atau *custom plugin* `compastian-integration` yang di-*version-control* di repository.
- **Zero Secrets in Git:** API secret, HMAC key, dan credential DB disuntikkan via *environment variable* (`wp-config.php` membaca `getenv()`).
- **Replay Protection:** Request keluar dari WordPress menyertakan `X-CG-Timestamp`; Go Gin menolak request dengan selisih waktu > 5 menit.
- **Isolasi Database:** Tidak ada microservice lain yang boleh terhubung ke `wp_cms_db`.
- **Hardening Runtime:** Nonaktifkan XML-RPC & file editor di admin (`DISALLOW_FILE_EDIT`), batasi akses `/wp-admin` dengan rate limit/IP atau SSO bila memungkinkan.

---

## 6. Arsitektur Hybrid Repository & Tata Kelola Kontrak

Model **Hybrid Repository** memadukan kemudahan kolaborasi/integrasi dari *monorepo* dengan fleksibilitas rilis independen dari *multi-repo*.

### 6.1 Struktur Lengkap Monorepo Utama (`compastian-group/`)

```text
compastian-group/
├── apps/
│   ├── corporate-wordpress/          # Custom theme, MU-plugins, CPT, wp-integration
│   ├── admin-dashboard/react/        # React + TypeScript Enterprise Dashboard
│   └── customer-portal/nextjs/       # Next.js + TypeScript Customer Portal
├── services/
│   ├── laravel/
│   │   ├── identity/                 # Identity domain service (8101)
│   │   ├── organization/             # Organization structure service (8102)
│   │   ├── hr/                       # HR & recruitment service (8103)
│   │   ├── crm/                      # CRM & leads service (8104)
│   │   └── administration/           # Internal admin & approvals (8105)
│   ├── java/
│   │   ├── order/                    # Order lifecycle & Saga (8301)
│   │   ├── inventory/                # Stock & warehouse reservation (8302)
│   │   └── billing/                  # Invoice & payment state (8303)
│   ├── typescript/
│   │   └── catalog/                  # NestJS Product Catalog (8201)
│   ├── python/
│   │   ├── ai/                       # AI inference API (8401)
│   │   ├── ml/                       # ML prediction & recommendation (8402)
│   │   ├── automation/               # Workflow & task automation (8403)
│   │   └── analytics/                # BI & Analytics API (8404)
│   ├── go/
│   │   ├── integration/              # External & WP adapter API (8501)
│   │   ├── webhook/                  # Webhook ingress/egress (8502)
│   │   └── search/                   # Search orchestration API (8503)
│   └── rust/
│       ├── event-processor/          # Async RabbitMQ consumer (8601)
│       └── realtime-engine/          # WebSocket / SSE distribution (8602)
├── infrastructure/
│   ├── gateway/                      # Kong declarative config (kong.yml) & Traefik dynamic/static config
│   ├── databases/                    # Init scripts per engine (PG, MySQL, Mongo, ES, ClickHouse)
│   ├── rabbitmq/                     # definitions.json (exchanges, queues, DLX, policies)
│   ├── redis/                        # redis.conf & ACL rules
│   ├── monitoring/                   # Prometheus, Grafana dashboards, Loki, OTel Collector
│   ├── docker/                       # Base Dockerfiles & Compose profile overrides
│   └── linux/                        # Hardening, firewall (UFW), backup & systemd scripts
├── contracts/
│   ├── openapi/                      # OpenAPI 3.1 specs per service
│   ├── asyncapi/                     # AsyncAPI 3.0 specs
│   ├── events/                       # Versioned event payload JSON Schemas
│   └── schemas/                      # Shared domain value-object schemas
├── tests/
│   ├── unit/
│   ├── integration/
│   ├── contract/
│   ├── e2e/                          # Playwright journeys
│   ├── security/                     # OWASP ZAP baseline/full configs
│   └── performance/                  # k6 load scripts
├── docs/
│   ├── architecture/
│   ├── adr/                          # Architecture Decision Records (0001-*.md)
│   ├── api/
│   ├── database/
│   ├── security/
│   └── deployment/
├── scripts/                          # Dev bootstrap, lint-contracts, smoke-test, backup-verify
├── .github/workflows/                # Reusable CI/CD workflows & path-filtered service pipelines
├── docker-compose.yml                # Profile-based local & baseline orchestration
├── .env.example                      # Template environment variables (NO real secrets)
├── Makefile                          # Shortcut developer commands (make up-core, make test, etc.)
└── README.md
```

### 6.2 Pemetaan Repository Per Framework (`<namafitur>-<framework>-<db>`)

Untuk kebutuhan **push per framework** dan visibilitas portofolio/HRD, setiap komponen disusun sebagai folder repository mandiri di root workspace dengan pola **`<namafitur>-<framework>-<db>`**:

| Repository / Folder | Framework & Bahasa | Database / Store | Isi / Service |
|---|---|---|---|
| `company-profile-wordpress-mysql` | WordPress (PHP) | MySQL (`wp_cms_db`) | Corporate website, CPT, & MU-plugin HMAC-SHA256 |
| `admin-dashboard-react-ts` | React + Vite + TypeScript | *(API via Kong)* | Enterprise internal admin dashboard |
| `customer-portal-nextjs-ts` | Next.js + TypeScript | *(API via Kong)* | Customer-facing portal & checkout |
| `erp-core-laravel-postgresql-mysql` | PHP 8.2 / Laravel 12 | PostgreSQL & MySQL | `identity` (8101), `organization` (8102), `hr` (8103), `crm` (8104), `administration` (8105) |
| `product-catalog-nestjs-mongodb` | TypeScript / NestJS | MongoDB (`catalog_db`) | `catalog` (8201) |
| `commerce-engine-springboot-postgresql-mysql` | Java 21 / Spring Boot | PostgreSQL & MySQL | `order` (8301), `inventory` (8302), `billing` (8303) |
| `reporting-api-aspnet-core-postgresql` | C# / ASP.NET Core 10 | PostgreSQL 16 (`reporting_db`) | `reporting` (8701) |
| `ai-analytics-fastapi-clickhouse-redis` | Python 3.12 / FastAPI | ClickHouse & Redis | `ai` (8401), `ml` (8402), `automation` (8403), `analytics` (8404) |
| `integration-search-go-gin-elasticsearch-redis` | Go 1.27 / Gin | Elasticsearch & Redis | `integration` (8501), `webhook` (8502), `search` (8503) |
| `event-realtime-rust-tokio-redis-clickhouse` | Rust / Tokio + Axum | Redis & ClickHouse (+ RabbitMQ) | `event-processor` (8601), `realtime-engine` (8602) |
| `platform-infra-docker-kong-rabbitmq` | Docker, Traefik, Kong, RabbitMQ, Prometheus, Grafana, Loki | All 6 DBs (Compose Profiles) | `docker-compose.yml`, gateway, RabbitMQ defs, SQL init, contracts, ADR, CI |

**Aturan Anti-Duplikasi:**
- Setelah sebuah service resmi dipisahkan ke repository sendiri, direktori source-nya **dihapus** dari monorepo (diganti referensi release tag/image di `docker-compose` / manifest deployment).
- **Kontrak tetap terpusat** di `compastian-group/contracts/` atau dipublikasikan sebagai *versioned artifact package* agar semua repository dapat melakukan *contract testing*.
- Gunakan **Conventional Commits** (`feat:`, `fix:`, `chore:`, `BREAKING CHANGE:`) dan **Semantic Versioning** (`vMAJOR.MINOR.PATCH`).
- Setiap keputusan arsitektur signifikan wajib dicatat dalam **ADR** di `docs/adr/NNNN-judul-keputusan.md`.

---

## 7. Infrastruktur Deployment, Jaringan & DevOps

### 7.1 Topologi Jaringan & Segmentasi

```mermaid
flowchart TB
    Internet["Internet (HTTPS :443)"] --> FW["Host Firewall (UFW) + DDoS/WAF Edge"]
    FW --> Traefik["Traefik Reverse Proxy (TLS Termination)"]

    subgraph EdgeNet["Network: edge_net"]
        Traefik
        Kong["Kong API Gateway"]
        WP["WordPress"]
        Next["Next.js Portal"]
        React["React Admin"]
    end

    subgraph AppNet["Network: app_net (Internal Only)"]
        Svc["18 Backend Microservices"]
        KC["Keycloak OIDC"]
        RMQ["RabbitMQ"]
    end

    subgraph DataNet["Network: data_net (No Direct External Access)"]
        PG["PostgreSQL"]
        MY["MySQL"]
        MG["MongoDB"]
        RD["Redis"]
        ES["Elasticsearch"]
        CH["ClickHouse"]
    end

    subgraph ObsNet["Network: obs_net"]
        Prom["Prometheus"]
        Graf["Grafana"]
        Loki["Loki"]
        OTel["OpenTelemetry Collector"]
    end

    Traefik -->|"www.compastian.com"| WP
    Traefik -->|"app.compastian.com"| Next
    Traefik -->|"admin.compastian.com"| React
    Traefik -->|"auth.compastian.com"| KC
    Traefik -->|"api.compastian.com"| Kong

    Kong --> Svc
    Svc --> RMQ
    Svc --> DataNet
    WP -.->|"S2S via Kong/Go"| Kong
    Svc --> OTel
    Prom --> Svc
    Graf --> Prom
    Graf --> Loki
```

**Pemisahan Peran Traefik vs Kong:**
- **Traefik** mengelola *domain routing*, sertifikat SSL/TLS otomatis, *redirect HTTP→HTTPS*, dan *security headers* dasar.
- **Kong** mengelola kebijakan API (*JWT verification*, *consumer rate limiting*, CORS, transformasi header, *API metrics*).
- Jangan meletakkan *rate limit* / *auth plugin* ganda yang saling bertentangan di Traefik dan Kong.

### 7.2 Docker Compose Profiles (Eksekusi Bertahap)

Agar mesin *developer* maupun VPS awal tidak terbebani menjalankan 18 service + 6 database sekaligus, gunakan **Docker Compose Profiles**:

| Profile | Komponen yang Dijalankan | Kegunaan | Estimasi RAM Minimum |
|---|---|---|---|
| `core` | Traefik, Kong, RabbitMQ, Redis, PostgreSQL | Fondasi minimum development & komunikasi | ~2.5 GB |
| `data-polyglot` | MySQL, MongoDB, Elasticsearch, ClickHouse | Menambahkan seluruh 6 engine database | ~4–6 GB |
| `identity` | Keycloak, Laravel Identity, Laravel Organization | Fase 3 (auth & struktur organisasi) | ~1.5 GB |
| `corporate` | WordPress, Go Integration API | Fase 4 (corporate site + form integration) | ~1 GB |
| `erp` | Laravel HR, CRM, Administration, React Dashboard | Fase 5 (internal management) | ~1.5 GB |
| `commerce` | NestJS Catalog, Next.js Portal, Spring Boot Order/Inventory/Billing | Fase 6 (e-commerce flow) | ~3–4 GB |
| `platform` | Go Webhook, Go Search, Rust Event Processor, Rust Realtime | Fase 7–8 (integration & streaming) | ~1 GB |
| `ai` | Python AI Inference, ML, Automation, Analytics | Fase 9–10 (AI & BI) | ~2–4 GB (tanpa GPU) |
| `observability` | Prometheus, Grafana, Loki, OpenTelemetry Collector | Monitoring, logging, tracing | ~1.5–2 GB |

### 7.3 Pemisahan Environment

| Aspek | Development | Staging | Production |
|---|---|---|---|
| **Tujuan** | Eksperimen fitur & *local debugging* | Validasi integrasi, E2E, *load test*, UAT | Layanan publik & operasional nyata |
| **Data** | *Dummy / seed data* | *Synthetic / anonymized data* | Data asli (terenkripsi & terbackup) |
| **Secrets** | `.env` lokal (di-ignore Git) | GitHub Environment Secrets / Vault | Secret Manager terpisah + rotasi berkala |
| **Deployment** | `docker compose --profile ... up` | Otomatis dari `main` setelah CI hijau | Manual *approval gate* + immutable tag SHA |
| **Observability** | Console logs / optional Grafana | Aktif penuh untuk *testing* alert | Aktif penuh + alerting ke channel tim |

### 7.4 Pipeline CI/CD per Service (GitHub Actions → GHCR)

```mermaid
flowchart LR
    PR["Pull Request"] --> Lint["1. Lint & Format"]
    Lint --> Unit["2. Unit Tests"]
    Unit --> Int["3. Integration & Contract Tests"]
    Int --> Scan["4. SAST / Dependency / Image Scan"]
    Scan --> Build["5. Build Docker Image (non-root)"]
    Build --> Push["6. Push GHCR (tag: SHA + SemVer)"]
    Push --> Stg["7. Deploy Staging"]
    Stg --> Smoke["8. Smoke & Playwright E2E"]
    Smoke --> App["9. Release Approval Gate"]
    App --> Prod["10. Deploy Production"]
    Prod --> Verify["11. Health Check & Auto/Manual Rollback"]
```

**Standar Deployment:**
- **Immutable image tag**: selalu gunakan `sha-<short>` atau `v1.2.3`, **jangan** hanya `:latest` di staging/production.
- **Health checks**: setiap service wajib menyediakan `/health/live` (liveness) dan `/health/ready` (readiness yang mengecek konektivitas DB/RabbitMQ).
- **Graceful shutdown**: tangani sinyal `SIGTERM`, selesaikan request yang sedang berjalan, tutup koneksi pool/broker dengan rapi.
- **Jalur Ekspansi Kubernetes:** Migrasi ke Kubernetes (k3s/EKS/GKE) hanya dipertimbangkan ketika jumlah node > 2, kebutuhan *autoscaling* otomatis mendesak, atau *multi-region HA* dibutuhkan.

### 7.5 Observability Stack & Golden Signals

| Pilar | Teknologi | Standar Implementasi |
|---|---|---|
| **Metrics** | Prometheus + Grafana | Setiap service mengekspor `/metrics` berisi 4 *Golden Signals*: **Latency** (p50/p95/p99), **Traffic** (RPS), **Errors** (5xx ratio), **Saturation** (CPU/RAM/pool/queue depth). |
| **Logging** | Loki + Promtail/Alloy | Seluruh log wajib berformat **structured JSON** (`timestamp`, `level`, `service`, `correlation_id`, `trace_id`, `message`, `error`). Tidak ada *plaintext multiline dump* atau logging PII/secret. |
| **Tracing** | OpenTelemetry (OTel Collector) | Propagasi W3C `traceparent` lintas HTTP (Kong/Traefik/services) dan RabbitMQ message headers. |
| **Alerting** | Grafana Alerting / Alertmanager | Alert hanya untuk kondisi *actionable*: error rate > 1% selama 5m, p95 latency melampaui SLO, DLQ bertambah, disk > 80%, backup gagal. |

---

## 8. Testing Strategy & Security Architecture (Defense in Depth)

### 8.1 Testing Matrix & CI Quality Gates

| Level Testing | Tool Utama | Target | Kapan Dijalankan |
|---|---|---|---|
| **Unit Test** | PHPUnit/Pest (Laravel), JUnit 5 (Spring), Pytest (Python), `go test` (Go), `cargo test` (Rust), Vitest (React/Next/Nest) | Logika bisnis murni, validasi, mapper | Setiap Pull Request (wajib lulus) |
| **Integration Test** | Testcontainers | Query DB nyata, migration, RabbitMQ publish/consume | PR & merge ke `main` |
| **Contract Test** | OpenAPI Validator (Spectral/Prism) + Pact | Kompatibilitas request/response & event schema antarservice | Setiap perubahan `contracts/` atau API |
| **API Collection Test** | Newman (Postman CLI) | Alur API end-to-end terkelompok | Staging deployment |
| **E2E Test** | Playwright | Journey pengguna nyata (WordPress Careers, Checkout, Admin RBAC) | Staging & sebelum release produksi |
| **Load / Performance** | k6 | Threshold p95 latency, throughput, perilaku saat lonjakan | Berkala & pre-major release |
| **Security Testing** | Trivy (image/FS), Dependency Audit, Semgrep/SAST, OWASP ZAP | Kerentanan CVE, misconfig, OWASP Top 10 | PR (scan cepat) & Staging (ZAP DAST) |

### 8.2 Centralized Identity & Authorization

1. **Protokol Identitas:** **Keycloak** bertindak sebagai *OIDC / OAuth 2.0 Identity Provider* terpusat (mendukung Authorization Code + PKCE untuk React/Next.js dan Client Credentials untuk komunikasi *service-to-service*).
2. **Pemisahan Peran Keycloak vs Laravel Identity:**
   - **Keycloak** menangani autentikasi, MFA, session SSO, rotasi *signing keys* (JWKS), dan penerbitan JWT.
   - **Laravel Identity** mengelola domain bisnis pengguna (relasi ke departemen, status karyawan/pelanggan, kebijakan aplikasi).
3. **Lifecycle Token:** Access token berumur pendek (`5–15 menit`); *refresh token rotation* aktif untuk klien interaktif.
4. **Zero-Trust Validation di Setiap Service:** Memvalidasi `iss` (issuer), `aud` (audience), `exp` (expiry), `signature` (JWKS), `scope`, serta **otorisasi di level resource** (bukan hanya "token valid").

### 8.3 Checklist Keamanan API & Infrastruktur

- [ ] HTTPS/TLS 1.2+ wajib untuk seluruh komunikasi eksternal (HSTS aktif).
- [ ] Validasi input ketat (tipe, panjang, format) dan batas ukuran payload (*request body limit*).
- [ ] *Rate limiting* berlapis (global per IP di edge, per consumer/endpoint di Kong).
- [ ] CORS dikonfigurasi dengan *allowlist* origin eksplisit (bukan `*` pada endpoint berautentikasi).
- [ ] Verifikasi *webhook signature* (HMAC-SHA256 + constant-time compare + timestamp window).
- [ ] Seluruh database dan RabbitMQ berada di `data_net`/`app_net` tanpa port terpublikasi ke internet publik.
- [ ] Container berjalan sebagai **non-root user** dan bila memungkinkan dengan *read-only root filesystem*.
- [ ] Secret disimpan di secret manager/environment (zero hardcoded credentials; aktifkan *secret scanning* di GitHub).
- [ ] Audit log *append-only* untuk tindakan sensitif (login, ubah role, persetujuan, refund, ubah stok manual).
- [ ] Review akses & patching dependensi dilakukan rutin.

### 8.4 Ringkasan Threat Model (STRIDE Fokus Tinggi)

| Area | Ancaman Utama | Mitigasi |
|---|---|---|
| **WordPress Forms / Webhooks** | Spoofing, Tampering, Replay, Flood | HMAC-SHA256, timestamp window, rate limit, sanitasi input, CAPTCHA/anti-spam. |
| **API Gateway & Microservices** | Broken Object Level Authorization (BOLA/IDOR) | Authorization check per resource ID + ownership/department di service domain. |
| **Order & Billing** | Double spending / Race condition / Price tampering | Kalkulasi harga ulang di server (bukan dari client), `Idempotency-Key`, DB row locking pada stok. |
| **Identity & Admin Dashboard** | Credential stuffing / Privilege escalation | MFA wajib untuk akun admin/exec, short-lived JWT, RBAC strict, audit log perubahan role. |
| **Supply Chain / Containers** | Compromised base image / vulnerable dependency | Pin base image version, Trivy scan di CI, minimal alpine/distroless image, non-root execution. |

---

## 9. Roadmap Implementasi 12 Fase

Urutan fase dirancang agar setiap fase menghasilkan artefak yang **dapat dijalankan dan diuji secara nyata**.

```mermaid
flowchart LR
    F1["F1: Architecture"] --> F2["F2: Infrastructure"]
    F2 --> F3["F3: Identity & Org"]
    F3 --> F4["F4: WordPress"]
    F3 --> F5["F5: ERP Admin"]
    F3 --> F6["F6: Commerce"]
    F4 --> F7["F7: Go Integration"]
    F6 --> F7
    F6 --> F8["F8: Rust Streaming"]
    F7 --> F8
    F8 --> F9["F9: AI & Automation"]
    F8 --> F10["F10: Search & Analytics"]
    F5 --> F11["F11: Testing & Security"]
    F9 --> F11
    F10 --> F11
    F11 --> F12["F12: Production"]
```

| Fase | Nama Fase | Fokus Pekerjaan & Deliverables Utama | Profile Docker | Exit Gate (Kriteria Lulus) |
|---|---|---|---|---|
| **1** | **Architecture Foundation** | Finalisasi domain boundary, naming convention, hybrid repo `compastian-group`, ADR awal, template service, Linux & Docker baseline. | — | Repo rapi, docs dasar (`ARCHITECTURE`, `ROADMAP`, `TODO`, ADR), konvensi OpenAPI/AsyncAPI siap. |
| **2** | **Infrastructure Foundation** | Setup 6 database dengan persistent volume, RabbitMQ definitions, Kong, Traefik, Compose Profiles, health check & backup baseline. | `core` + `data-polyglot` | Seluruh dependency sehat, data persisten setelah restart, jaringan terisolasi. |
| **3** | **Identity & Organization** | Setup Keycloak realm/clients, Laravel Identity & Organization, RBAC, audit log, S2S authentication. | `core` + `identity` | Login OIDC sukses, JWT tervalidasi di Kong & service, CRUD organisasi/role teruji. |
| **4** | **Corporate Website** | WordPress custom theme, CPT, halaman korporat, form Careers/Contact/Partnership, integrasi awal via Go Gin. | `corporate` | Website tampil responsif & form Careers/Contact masuk aman ke backend target. |
| **5** | **Enterprise Management** | Laravel HR, CRM, Administration, React Admin Dashboard dengan role-based views & integrasi API. | `erp` | Alur rekrutmen (WP→HR) & lead (WP→CRM) dapat dikelola di dashboard internal. |
| **6** | **Commerce Platform** | NestJS Catalog, Next.js Customer Portal, Spring Boot Order/Inventory/Billing, payment sandbox, Saga kompensasi. | `commerce` | Alur lengkap katalog → checkout → reservasi stok → invoice → bayar/batal lulus E2E. |
| **7** | **Go Integration Platform** | Go Gin External Integration, Webhook Management, Search API, provider adapters, signature verification & retry. | `platform` | Webhook eksternal terverifikasi HMAC, replay ditolak, retry outbound berjalan. |
| **8** | **Rust Processing Platform** | Tokio Event Processor & Realtime Engine, RabbitMQ consumers, deduplikasi, backpressure, benchmark. | `platform` | Throughput/latency terukur, pesan duplikat terabaikan, WebSocket push live ke dashboard. |
| **9** | **AI & Automation** | FastAPI AI Inference, ML Prediction/Recommendation, Automation workflows, model versioning & evaluasi. | `ai` | Endpoint inferensi/rekomendasi aktif & automation berjalan dari event bisnis nyata. |
| **10** | **Search & Analytics** | Pipeline indexing Elasticsearch & warehouse ClickHouse via Event Processor, koneksi ke Analytics API & Dashboard. | `ai` + `data-polyglot` | Pencarian produk *full-text* cepat & grafik BI agregasi penjualan tampil akurat. |
| **11** | **Testing & Security** | Suite unit/integration/contract/E2E/k6 penuh, OWASP ZAP, Trivy scan, access review, backup restore & failure drills. | Semua + `observability` | Tidak ada temuan Critical/High terbuka, restore drill berhasil dalam target RPO/RTO. |
| **12** | **Production Deployment** | GitHub Actions CD ke VPS Linux via GHCR, HTTPS aktif, Prometheus/Grafana/Loki/OTel penuh, rollback drill, runbooks. | Production Stack | Ekosistem online, terpantau 24/7, smoke test hijau, dokumentasi rilis lengkap. |

---

## 10. Definition of Done (DoD) Production Readiness

Sebuah microservice **hanya** dinyatakan selesai (*Done*) dan layak masuk *staging/production* apabila seluruh 10 kriteria berikut terpenuhi:

| No. | Kriteria | Syarat Minimum Wajib |
|---|---|---|
| 1 | **Source Code** | Tersimpan di repository sesuai aturan hybrid, terstruktur, ter-lint, dan memiliki `README.md` (setup lokal + env vars). |
| 2 | **Docker** | Memiliki `Dockerfile` multi-stage, berjalan sebagai *non-root*, ukuran ramping, dan teruji di Compose. |
| 3 | **API & Event Contract** | Spesifikasi **OpenAPI 3.1** (dan **AsyncAPI 3.0** bila memakai event) terbaru dengan contoh request/response. |
| 4 | **Database** | Kepemilikan DB jelas, migration *versioned* (backward-compatible), index tervalidasi, dan masuk daftar backup. |
| 5 | **Testing** | Unit test & integration test (Testcontainers bila menyentuh DB/broker) lulus otomatis di CI. |
| 6 | **Security** | Autentikasi & otorisasi level resource aktif, validasi input, zero hardcoded secrets, dependency/image scan bersih dari CVE kritis. |
| 7 | **Monitoring** | Endpoint `/health/live`, `/health/ready`, dan `/metrics` (Prometheus) tersedia & terhubung. |
| 8 | **Logging & Tracing** | Structured JSON logs dengan `correlation_id` dan propagasi trace context OpenTelemetry. |
| 9 | **CI/CD** | Pipeline GitHub Actions otomatis untuk build, test, scan, push image GHCR ber-tag immutable, dan rollback jelas. |
| 10 | **Documentation** | Panduan setup, daftar konfigurasi/env, langkah deployment, dan catatan *troubleshooting* / *runbook*. |

---

## 11. Manajemen Risiko, Trade-off & Pengendalian

| Risiko | Prob. | Dampak | Mitigasi Preventif | Deteksi & Rencana Pemulihan |
|---|---|---|---|---|
| **Terlalu banyak service terlalu dini** | Tinggi | Tinggi | Implementasi bertahap mengikuti 12 fase; mulai dari Core Foundation & Identity. | Review lingkup setiap akhir fase; tunda pemisahan service jika belum ada alasan operasional. |
| **Infrastruktur lokal/VPS berat** | Tinggi | Sedang | Gunakan **Docker Compose Profiles**; jalankan hanya profil fase aktif. | Pantau penggunaan RAM/CPU host; *scale* vertikal VPS hanya saat profil bertambah. |
| **Kompleksitas komunikasi lintas 6 bahasa** | Sedang | Tinggi | Disiplin penuh pada OpenAPI, AsyncAPI, JSON Schema versioning, & standard event envelope. | Contract test di CI menggagalkan PR yang merusak kompatibilitas konsumen. |
| **Duplikasi / inkonsistensi data** | Sedang | Tinggi | *Single source of truth* per service; Elasticsearch & ClickHouse strictly *derived*. | Gunakan transactional outbox, idempotency, dan *Saga compensating action*. |
| **Debugging lintas service sulit** | Tinggi | Sedang | Wajib `X-Correlation-ID` + OpenTelemetry + Loki terpusat sejak fase awal. | Panel Grafana menampilkan jejak *trace_id* untuk memutus waktu investigasi. |
| **Biaya & beban operasional tinggi** | Sedang | Sedang | Automasi backup, patching, container scanning, alerting *actionable*, dan *runbooks*. | Konsolidasi VPS pada tahap awal; hindari managed cluster mahal sebelum trafik membuktikannya. |
| **Kegagalan backup saat insiden nyata** | Rendah | Kritis | Backup terenkripsi otomatis dengan retensi terstruktur di lokasi terpisah. | *Restore drill* terjadwal sebelum produksi (Fase 11) dan secara berkala. |
| **Drift antara monorepo & multi-repo** | Sedang | Sedang | Hapus source dari monorepo setelah ekstraksi; gunakan release tag & immutable image GHCR. | Automated CI check terhadap versi kontrak & manifest deployment. |

---

## 12. Milestone Pertama — Compastian Core Foundation

Milestone pertama **tidak** berfokus pada tampilan dashboard atau fitur bisnis. Tujuannya adalah memastikan seluruh fondasi yang akan dipakai oleh 18 microservices dapat dibangun ulang secara deterministik, aman, dan terpantau.

### 12.1 Checklist Deliverable Milestone 1

- [ ] Repository GitHub `compastian-group` dibuat dengan aturan hybrid repository & branch protection.
- [ ] Struktur folder lengkap & template service minimum (README, Dockerfile, health endpoint, CI stub).
- [ ] Dokumen inti tersedia: `ARCHITECTURE.md`, `ROADMAP.md`, `TODO.md`, dan minimal 3 ADR awal (mis. ADRs untuk Hybrid Repo, Polyglot DB Ownership, dan Kong+Traefik).
- [ ] `docker-compose.yml` berbasis **profiles** dan panduan Linux development setup teruji dari nol.
- [ ] Keenam engine database (PostgreSQL, MySQL, MongoDB, Redis, Elasticsearch, ClickHouse) aktif pada profil `core` / `data-polyglot` dengan *persistent volumes* dan *health checks*.
- [ ] RabbitMQ berjalan dengan `definitions.json` awal (exchange `compastian.events`, retry, DLX).
- [ ] Traefik & Kong terkonfigurasi dengan *routing* dasar dan *TLS local/staging*.
- [ ] Stack observability dasar (Prometheus, Grafana, Loki, OTel) dapat menerima metric & log dari minimal satu service contoh.
- [ ] Workflow GitHub Actions CI dasar berjalan (lint, contract check, image build check, secret scan).
- [ ] Konvensi & contoh awal OpenAPI 3.1 + AsyncAPI 3.0 + JSON Schema event envelope berada di `contracts/`.

### 12.2 Smoke Test Kelulusan Milestone 1

Milestone 1 dinyatakan **LULUS** jika seluruh verifikasi berikut berhasil dijalankan dari panduan dokumentasi tanpa intervensi manual tersembunyi:

1. Menjalankan `docker compose --profile core up -d` menghasilkan status `healthy` pada seluruh container fondasi.
2. Data uji yang ditulis ke database tetap ada setelah `docker compose down && docker compose --profile core up -d`.
3. Tidak ada secret/credential asli yang tercatat di riwayat Git (`git log`).
4. Pipeline GitHub Actions CI lulus hijau pada Pull Request uji coba.
5. Minimal **satu service contoh** dapat diakses melalui Traefik → Kong dengan `X-Correlation-ID` serta berhasil mempublikasi dan mengonsumsi satu pesan uji melalui RabbitMQ.

### 12.3 Urutan Eksekusi Setelah Milestone 1

Setelah *Core Foundation* lulus, segera lanjutkan ke **Fase 3 — Identity & Organization**:
1. Deploy dan konfigurasi **Keycloak** (realm `compastian`, client OIDC untuk dashboard/portal/S2S).
2. Bangun **Laravel Identity Service** (`8101`) & **Laravel Organization Service** (`8102`).
3. Aktifkan validasi JWT di **Kong**.

Keduanya menjadi prasyarat keamanan dan struktur organisasi bagi seluruh lapisan berikutnya: integrasi WordPress, HR, CRM, React Admin Dashboard, dan Commerce Platform.

---

> **Prinsip Penutup:** Compastian Group harus menjadi **satu ekosistem yang benar-benar berjalan**, bukan sekadar kumpulan teknologi dalam diagram. Setiap service wajib memiliki batas domain, kontrak, pengujian, dokumentasi, deployment, dan observability yang jelas.

*Compastian Group • Final Architecture Blueprint • Version 1.0 (Elaboration Edition)*
