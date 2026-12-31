from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER, TA_LEFT
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import mm
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, PageBreak,
    KeepTogether, HRFlowable, ListFlowable, ListItem
)
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfbase import pdfmetrics
from reportlab.lib.colors import HexColor
from xml.sax.saxutils import escape
import os

out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "Compastian_Group_Blueprint_Final.pdf")

# Typography
font_regular = "Helvetica"
font_bold = "Helvetica-Bold"
font_italic = "Helvetica-Oblique"

styles = getSampleStyleSheet()
styles.add(ParagraphStyle(
    name="CoverTitle", parent=styles["Title"], fontName=font_bold,
    fontSize=27, leading=33, textColor=HexColor("#14243A"),
    alignment=TA_CENTER, spaceAfter=10
))
styles.add(ParagraphStyle(
    name="CoverSub", parent=styles["Normal"], fontName=font_regular,
    fontSize=11, leading=17, textColor=HexColor("#526174"),
    alignment=TA_CENTER, spaceAfter=8
))
styles.add(ParagraphStyle(
    name="H1x", parent=styles["Heading1"], fontName=font_bold,
    fontSize=17, leading=22, textColor=HexColor("#14243A"),
    spaceBefore=8, spaceAfter=9, keepWithNext=True
))
styles.add(ParagraphStyle(
    name="H2x", parent=styles["Heading2"], fontName=font_bold,
    fontSize=12.5, leading=16, textColor=HexColor("#1D547A"),
    spaceBefore=9, spaceAfter=6, keepWithNext=True
))
styles.add(ParagraphStyle(
    name="Bodyx", parent=styles["BodyText"], fontName=font_regular,
    fontSize=9, leading=13.2, textColor=HexColor("#253244"),
    spaceAfter=5
))
styles.add(ParagraphStyle(
    name="Smallx", parent=styles["BodyText"], fontName=font_regular,
    fontSize=7.6, leading=10.2, textColor=HexColor("#526174"),
    spaceAfter=3
))
styles.add(ParagraphStyle(
    name="TableHeadx", parent=styles["BodyText"], fontName=font_bold,
    fontSize=7.5, leading=9, textColor=colors.white
))
styles.add(ParagraphStyle(
    name="TableCellx", parent=styles["BodyText"], fontName=font_regular,
    fontSize=7.3, leading=9.4, textColor=HexColor("#253244")
))
styles.add(ParagraphStyle(
    name="CodeX", parent=styles["Code"], fontName="Courier",
    fontSize=7.1, leading=9, textColor=HexColor("#203047"),
    backColor=HexColor("#F2F5F8"), borderPadding=7,
    leftIndent=5, rightIndent=5, spaceBefore=4, spaceAfter=7
))
styles.add(ParagraphStyle(
    name="CalloutX", parent=styles["BodyText"], fontName=font_bold,
    fontSize=9, leading=13, textColor=HexColor("#174B36"),
    backColor=HexColor("#EAF5EF"), borderPadding=8,
    spaceBefore=5, spaceAfter=8
))

def P(text, style="Bodyx"):
    return Paragraph(text, styles[style])

def bullet(text):
    return Paragraph("• " + text, styles["Bodyx"])

def make_table(headers, rows, widths=None):
    data = [[P(escape(str(h)), "TableHeadx") for h in headers]]
    for row in rows:
        data.append([P(str(c), "TableCellx") for c in row])
    t = Table(data, colWidths=widths, repeatRows=1, hAlign="LEFT")
    t.setStyle(TableStyle([
        ("BACKGROUND", (0,0), (-1,0), HexColor("#183B56")),
        ("TEXTCOLOR", (0,0), (-1,0), colors.white),
        ("GRID", (0,0), (-1,-1), 0.35, HexColor("#D5DEE7")),
        ("VALIGN", (0,0), (-1,-1), "TOP"),
        ("LEFTPADDING", (0,0), (-1,-1), 6),
        ("RIGHTPADDING", (0,0), (-1,-1), 6),
        ("TOPPADDING", (0,0), (-1,-1), 5),
        ("BOTTOMPADDING", (0,0), (-1,-1), 5),
        ("ROWBACKGROUNDS", (0,1), (-1,-1), [colors.white, HexColor("#F6F8FA")]),
    ]))
    return t

story = []

# Cover
story += [
    Spacer(1, 28*mm),
    P("COMPASTIAN GROUP", "CoverTitle"),
    P("FINAL ARCHITECTURE BLUEPRINT", "CoverSub"),
    Spacer(1, 5*mm),
    HRFlowable(width="55%", thickness=2, color=HexColor("#2B789B"), hAlign="CENTER"),
    Spacer(1, 8*mm),
    P("<b>Unified Digital Enterprise Ecosystem</b>", "CoverSub"),
    P("Single Company • Integrated WordPress • Hybrid Repository • Polyglot Microservices", "CoverSub"),
    Spacer(1, 17*mm),
    make_table(
        ["Keputusan arsitektur", "Ketetapan"],
        [
            ["Struktur organisasi", "Single company; seluruh departemen berada dalam satu organisasi."],
            ["Corporate website", "WordPress terintegrasi dengan HR, CRM, katalog, dan identity melalui API."],
            ["Repository", "Hybrid: monorepo sebagai sumber integrasi dan repository terpisah untuk deployment independen."],
            ["Backend", "Laravel, NestJS, Spring Boot, FastAPI, Go Gin, dan Rust/Tokio."],
            ["Database", "PostgreSQL, MySQL, MongoDB, Redis, Elasticsearch, dan ClickHouse."],
            ["Infrastructure", "Docker, Linux, Kong, Traefik, RabbitMQ, GitHub Actions, GHCR."],
            ["Quality", "Automated testing, security engineering, monitoring, logging, dan tracing."],
        ],
        [42*mm, 116*mm]
    ),
    Spacer(1, 16*mm),
    P("Dokumen rancangan teknis dan urutan implementasi", "CoverSub"),
    P("Versi 1.0 • 30 Desember 2026", "CoverSub"),
    PageBreak()
]

# Contents
story += [
    P("Daftar Isi", "H1x"),
    P("1. Visi dan ruang lingkup", "Bodyx"),
    P("2. Arsitektur teknologi final", "Bodyx"),
    P("3. Polyglot database architecture", "Bodyx"),
    P("4. Komunikasi antarservice dan workflow", "Bodyx"),
    P("5. Integrasi WordPress", "Bodyx"),
    P("6. Repository hybrid", "Bodyx"),
    P("7. Infrastruktur deployment dan DevOps", "Bodyx"),
    P("8. Testing dan security architecture", "Bodyx"),
    P("9. Roadmap implementasi 12 fase", "Bodyx"),
    P("10. Definition of Done", "Bodyx"),
    P("11. Risiko dan pengendalian", "Bodyx"),
    P("12. Milestone pertama dan checklist", "Bodyx"),
    Spacer(1, 5*mm),
    P("<b>Prinsip utama:</b> semua teknologi dipertahankan, tetapi implementasinya bertahap. Setiap teknologi harus memiliki tanggung jawab dan workload yang nyata; bukan sekadar ditambahkan untuk memenuhi daftar teknologi.", "CalloutX"),
    P("1. Visi dan ruang lingkup", "H1x"),
    P("Compastian Group dirancang sebagai satu perusahaan teknologi dengan departemen yang terhubung melalui sistem digital terpadu. Tidak ada holding atau anak perusahaan pada blueprint ini. Seluruh unit merupakan bagian dari satu organisasi dan menggunakan identitas, kebijakan akses, serta tata kelola yang konsisten.", "Bodyx"),
    P("Ruang lingkup bisnis dan sistem", "H2x"),
]
for x in [
    "Corporate Website dan Public Relations.",
    "Enterprise Resource Planning (ERP).",
    "Customer Relationship Management (CRM).",
    "Human Resource Management (HRM).",
    "E-Commerce dan Product Management.",
    "Order, Inventory, dan Warehouse.",
    "Billing dan Finance.",
    "AI, Machine Learning, dan Business Intelligence.",
    "Marketing dan Sales Automation.",
    "Internal Administration dan Developer Operations."
]:
    story.append(bullet(x))
story += [
    P("Struktur organisasi digital", "H2x"),
    make_table(["Departemen", "Tanggung jawab sistem"], [
        ["Executive Management", "Kebijakan perusahaan, persetujuan, KPI, dan overview operasional."],
        ["Technology & Engineering", "Software engineering, platform, infrastructure, R&D, dan release."],
        ["Business & Operations", "ERP, CRM, order, inventory, billing, dan proses bisnis."],
        ["Marketing & Sales", "Campaign, lead generation, customer acquisition, dan partnership."],
        ["Human Resources", "Recruitment, employee records, attendance, dan pengembangan SDM."],
        ["AI & Data", "Machine learning, automation, analytics, dan data governance."],
        ["Security & Compliance", "Identity, access control, audit, risk, dan security policy."]
    ], [43*mm, 115*mm]),
    PageBreak()
]

# Architecture
story += [
    P("2. Arsitektur teknologi final", "H1x"),
    P("Arsitektur menggunakan domain-driven microservices. Pembagian bahasa dan framework didasarkan pada tanggung jawab domain, kebutuhan integrasi, serta karakteristik workload.", "Bodyx"),
    P("Frontend dan corporate platform", "H2x"),
    make_table(["Komponen", "Teknologi", "Tanggung jawab"], [
        ["Corporate Website", "WordPress", "Profil perusahaan, berita, layanan, karier, dan konten publik."],
        ["Corporate Admin", "WordPress Admin", "Manajemen konten dan publikasi."],
        ["Enterprise Dashboard", "React + TypeScript", "Antarmuka operasional internal."],
        ["Backend Admin API", "Laravel", "API administrasi dan integrasi dashboard."],
        ["Customer Portal", "Next.js + TypeScript", "Portal pelanggan, katalog, akun, dan checkout."],
        ["API Gateway", "Kong", "Routing API, policy, rate limiting, dan kontrol akses."]
    ], [37*mm, 42*mm, 79*mm]),
    P("Backend microservices", "H2x"),
    make_table(["No.", "Service", "Bahasa / framework", "Tanggung jawab"], [
        ["1", "Identity", "PHP / Laravel", "User, identity domain, role, permission."],
        ["2", "Organization", "PHP / Laravel", "Organisasi, departemen, struktur perusahaan."],
        ["3", "HR Management", "PHP / Laravel", "Recruitment, employee, attendance."],
        ["4", "CRM", "PHP / Laravel", "Lead, customer, sales pipeline."],
        ["5", "Administration", "PHP / Laravel", "Administrasi dan internal operations."],
        ["6", "Product Catalog", "TypeScript / NestJS", "Catalog API dan product management."],
        ["7", "Order Management", "Java / Spring Boot", "Order lifecycle dan checkout."],
        ["8", "Inventory Management", "Java / Spring Boot", "Stock, warehouse, reservation."],
        ["9", "Billing & Finance", "Java / Spring Boot", "Invoice, billing, payment state."],
        ["10", "AI Inference", "Python / FastAPI", "Model inference dan AI API."],
        ["11", "Machine Learning", "Python / FastAPI", "Prediction dan recommendation."],
        ["12", "Automation", "Python / FastAPI", "Workflow dan task automation."],
        ["13", "Analytics", "Python / FastAPI", "Business intelligence API."],
        ["14", "External Integration", "Go / Gin", "Adapter API ke provider eksternal."],
        ["15", "Webhook Management", "Go / Gin", "Webhook ingress, validation, delivery."],
        ["16", "Search API", "Go / Gin", "Search orchestration dan query API."],
        ["17", "Event Processor", "Rust / Tokio", "Asynchronous event processing."],
        ["18", "Realtime Engine", "Rust / Tokio", "Realtime distribution dan WebSocket."]
    ], [9*mm, 37*mm, 43*mm, 69*mm]),
    P("<b>Catatan:</b> NestJS adalah backend TypeScript untuk Catalog Service; Next.js tetap menjadi framework customer-facing frontend. Rust/Tokio digunakan pada workload asynchronous atau realtime yang terukur. Jangan memindahkan proses ke Rust hanya demi penggunaan bahasa.", "CalloutX"),
    P("Batas tanggung jawab teknologi", "H2x"),
    P("Laravel menangani domain administrasi perusahaan; Spring Boot menangani transaksi bisnis inti; FastAPI menangani AI, ML, automation, dan analytics; Gin menangani integrasi eksternal, webhook, dan search API; Rust menangani event processing dan realtime workloads; WordPress mengelola konten publik.", "Bodyx"),
    PageBreak()
]

# Databases
story += [
    P("3. Polyglot database architecture", "H1x"),
    P("Enam teknologi database dipertahankan. Setiap service memiliki data ownership yang jelas. Database tidak dibagi sebagai satu skema lintas service; integrasi dilakukan melalui API atau event.", "Bodyx"),
    make_table(["Database", "Peran", "Contoh penggunaan"], [
        ["PostgreSQL", "Relational transactional database", "Identity, organization, CRM, order, inventory."],
        ["MySQL", "Relational database", "HR, billing, finance, WordPress CMS."],
        ["MongoDB", "Document database", "Product metadata dan dokumen fleksibel."],
        ["Redis", "In-memory data store", "Cache, rate limit, temporary state, session."],
        ["Elasticsearch", "Search engine", "Full-text search, product indexing, filtering."],
        ["ClickHouse", "Columnar analytics database", "Event history, sales aggregation, BI."]
    ], [34*mm, 49*mm, 75*mm]),
    P("Database ownership matrix", "H2x"),
    make_table(["Service", "Database", "Ownership"], [
        ["Identity", "PostgreSQL", "Identity DB"],
        ["Organization", "PostgreSQL", "Organization DB"],
        ["HR", "MySQL", "HR DB"],
        ["CRM", "PostgreSQL", "CRM DB"],
        ["Catalog", "MongoDB", "Catalog DB"],
        ["Order", "PostgreSQL", "Order DB"],
        ["Inventory", "PostgreSQL", "Inventory DB"],
        ["Billing", "MySQL", "Billing DB"],
        ["WordPress", "MySQL", "CMS DB"],
        ["Search", "Elasticsearch", "Derived search index"],
        ["Analytics", "ClickHouse", "Derived analytics warehouse"],
        ["Shared infrastructure", "Redis", "Cache / ephemeral state"]
    ], [43*mm, 43*mm, 72*mm]),
    P("Aturan data ownership", "H2x")
]
for x in [
    "Service hanya boleh menulis ke database yang menjadi tanggung jawabnya.",
    "Service lain tidak boleh mengakses tabel internal service secara langsung.",
    "Data lintas domain diambil melalui API atau event contract.",
    "Elasticsearch dan ClickHouse berisi data turunan; bukan sumber kebenaran transaksi.",
    "Redis tidak boleh menjadi satu-satunya penyimpanan transaksi penting.",
    "Gunakan migration, backup, restore test, retention, dan data classification per database."
]:
    story.append(bullet(x))
story += [
    P("Rasionalisasi", "H2x"),
    P("Polyglot persistence berguna jika karakteristik workload berbeda. Hindari menyimpan data identik di banyak database tanpa kebutuhan. Setiap tambahan database menambah biaya operasional, backup, monitoring, patching, dan keahlian yang harus dikelola.", "CalloutX"),
    PageBreak()
]

# Communication
story += [
    P("4. Komunikasi antarservice dan workflow", "H1x"),
    make_table(["Mekanisme", "Teknologi", "Kegunaan"], [
        ["Synchronous API", "REST / HTTP", "Request-response dan query lintas domain."],
        ["API Gateway", "Kong", "API routing, policy, rate limit, auth enforcement."],
        ["Reverse proxy", "Traefik", "Domain routing, TLS termination."],
        ["Asynchronous messaging", "RabbitMQ", "Event distribution dan background processing."],
        ["Caching", "Redis", "Cache dan temporary state."],
        ["Webhook", "Go Gin", "Integrasi provider dan sistem eksternal."],
        ["Event processing", "Rust / Tokio", "Consumer asynchronous dan realtime."],
        ["API contracts", "OpenAPI", "Dokumentasi REST API."],
        ["Event contracts", "AsyncAPI / JSON Schema", "Dokumentasi event dan payload."]
    ], [39*mm, 45*mm, 74*mm]),
    P("Workflow recruitment dari WordPress", "H2x"),
    P("WordPress Careers → Go Gin Integration API → Laravel HR Service → HR database → RabbitMQ → Notification / AI processing.", "CalloutX"),
    P("Workflow order dan billing", "H2x"),
    P("Next.js Customer Portal → Kong → Java Order Service → Java Inventory Service → Java Billing Service → RabbitMQ → Rust Event Processor → Python Analytics.", "CalloutX"),
    P("Workflow analytics", "H2x"),
    P("Business services menerbitkan event melalui transactional outbox. Event masuk RabbitMQ, diproses consumer Rust atau Python, kemudian data turunan dikirim ke ClickHouse. Analytics API membaca hasil agregasi untuk dashboard.", "Bodyx"),
    P("Reliability requirements", "H2x")
]
for x in [
    "Idempotency key untuk request yang dapat diulang.",
    "Transactional outbox agar perubahan database dan publikasi event tidak kehilangan konsistensi.",
    "Retry dengan exponential backoff dan Dead Letter Queue.",
    "Event versioning dan schema validation.",
    "Correlation ID untuk menelusuri satu transaksi lintas service.",
    "Timeout, circuit breaker, dan bounded retries.",
    "Saga Pattern dengan compensating action untuk transaksi lintas service."
]:
    story.append(bullet(x))
story += [
    P("Contoh Saga: bila pembayaran gagal setelah stok direservasi, Order Service memulai kompensasi untuk melepas reservasi stok. Jangan mengandalkan distributed database transaction lintas service.", "CalloutX"),
    PageBreak()
]

# WordPress
story += [
    P("5. WordPress sebagai bagian resmi ekosistem", "H1x"),
    P("WordPress menjadi corporate CMS dan kanal publik resmi Compastian Group. WordPress tetap merupakan aplikasi independen dengan database MySQL sendiri, tetapi terintegrasi dengan domain internal melalui API.", "Bodyx"),
    make_table(["Halaman / fitur", "Fungsi"], [
        ["Home", "Identitas perusahaan, ringkasan layanan, CTA."],
        ["About", "Profil, sejarah, dan struktur perusahaan."],
        ["Vision & Mission", "Visi, misi, dan nilai perusahaan."],
        ["Services", "Layanan teknologi dan solusi bisnis."],
        ["Products", "Produk dan solusi digital."],
        ["News & Insights", "Berita, artikel, pengumuman."],
        ["Careers", "Lowongan dan formulir lamaran."],
        ["Contact", "Kontak, inquiry, dan partnership."]
    ], [48*mm, 110*mm]),
    P("Integrasi WordPress", "H2x"),
    make_table(["Fitur WordPress", "Tujuan", "Metode"], [
        ["Recruitment form", "Laravel HR", "Go Gin API / signed request"],
        ["Contact form", "Laravel CRM", "Go Gin API"],
        ["Partnership form", "Laravel CRM", "Go Gin API"],
        ["Product information", "Catalog Service", "REST API"],
        ["Customer account", "Identity", "OIDC / OAuth 2.0"],
        ["News analytics", "Analytics", "Event API / tracking."]
    ], [42*mm, 49*mm, 67*mm]),
    P("Standar keamanan WordPress", "H2x")
]
for x in [
    "Gunakan HTTPS, update core/theme/plugin, dan minimalkan plugin.",
    "Simpan secret di environment atau secret manager, bukan di repository.",
    "Validasi dan sanitasi input formulir.",
    "Gunakan webhook signature atau credential server-to-server.",
    "Batasi akses WordPress ke API sesuai scope.",
    "Jangan berikan akses database langsung ke service lain."
]:
    story.append(bullet(x))
story += [
    P("WordPress dapat menggunakan custom post types untuk layanan, produk, berita, dan lowongan. Konten publik dikelola CMS, sedangkan data operasional tetap dimiliki service domain terkait.", "Bodyx"),
    PageBreak()
]

# Repo
story += [
    P("6. Repository hybrid", "H1x"),
    P("Repository utama menjadi sumber integrasi, dokumentasi, contract, dan development. Repository khusus digunakan ketika service perlu lifecycle deployment, ownership, atau release independen.", "Bodyx"),
    P("Struktur monorepo utama", "H2x"),
]
tree = """compastian-group/
├── apps/
│   ├── corporate-wordpress/
│   ├── admin-dashboard/react/
│   └── customer-portal/nextjs/
├── services/
│   ├── laravel/{identity,organization,hr,crm,administration}/
│   ├── java/{order,inventory,billing}/
│   ├── typescript/catalog/
│   ├── python/{ai,ml,automation,analytics}/
│   ├── go/{integration,webhook,search}/
│   └── rust/{event-processor,realtime-engine}/
├── infrastructure/
│   ├── gateway/
│   ├── databases/
│   ├── rabbitmq/
│   ├── redis/
│   ├── monitoring/
│   ├── docker/
│   └── linux/
├── contracts/{openapi,asyncapi,events,schemas}/
├── tests/{unit,integration,contract,e2e,security,performance}/
├── docs/{architecture,adr,api,database,security,deployment}/
├── scripts/
├── .github/workflows/
├── docker-compose.yml
├── .env.example
├── Makefile
└── README.md"""
story.append(P(tree.replace("&","&amp;").replace("<","&lt;").replace(">","&gt;"), "CodeX"))
story += [
    P("Repository deployment strategy", "H2x"),
    make_table(["Repository", "Isi"], [
        ["compastian-group", "Monorepo utama, contracts, dokumentasi, dan integrasi."],
        ["compastian-identity", "Identity service setelah dipisahkan."],
        ["compastian-commerce", "Order, inventory, billing."],
        ["compastian-intelligence", "Python AI, ML, automation, analytics."],
        ["compastian-platform", "Go, Rust, dan komponen platform."],
        ["compastian-corporate", "WordPress theme dan custom plugins."]
    ], [49*mm, 109*mm]),
    P("Aturan repository", "H2x")
]
for x in [
    "Hindari duplikasi source antara monorepo dan repository service.",
    "Gunakan Git tags, semantic versioning, release notes, dan image tags.",
    "Setiap service memiliki Dockerfile, tests, health check, dan pipeline sendiri.",
    "Shared contracts memiliki versioning dan backward compatibility policy.",
    "Perubahan lintas service harus melalui pull request dan integration tests."
]:
    story.append(bullet(x))
story += [PageBreak()]

# Devops
story += [
    P("7. Infrastruktur deployment dan DevOps", "H1x"),
    make_table(["Layer", "Teknologi", "Fungsi"], [
        ["Operating System", "Ubuntu Server", "Host environment."],
        ["Container", "Docker", "Isolasi dan packaging service."],
        ["Orchestration awal", "Docker Compose", "Development dan deployment awal."],
        ["API Gateway", "Kong", "API policies dan routing."],
        ["Reverse Proxy", "Traefik", "Domain routing dan TLS."],
        ["Message Broker", "RabbitMQ", "Asynchronous messaging."],
        ["CI/CD", "GitHub Actions", "Build, test, scan, release, deploy."],
        ["Registry", "GHCR", "Penyimpanan container images."],
        ["Metrics", "Prometheus", "Metrics collection."],
        ["Dashboard", "Grafana", "Monitoring visualization."],
        ["Logging", "Loki", "Centralized logs."],
        ["Tracing", "OpenTelemetry", "Distributed tracing."]
    ], [39*mm, 45*mm, 74*mm]),
    P("Environment separation", "H2x"),
    make_table(["Environment", "Aturan"], [
        ["Development", "Local Docker Compose, test data, developer secrets."],
        ["Staging", "Konfigurasi mirip production, integration dan acceptance testing."],
        ["Production", "Credential terpisah, backup, monitoring, access restriction, release approval."]
    ], [38*mm, 120*mm]),
    P("CI/CD pipeline per service", "H2x"),
    P("Pull request → lint → unit tests → integration / contract tests → dependency and image scan → build Docker image → push GHCR → deploy staging → smoke / E2E tests → approval → production deployment → health verification.", "CalloutX"),
    P("Deployment principles", "H2x")
]
for x in [
    "Build image secara independen per service.",
    "Gunakan immutable image tag berbasis commit SHA atau release version.",
    "Jangan menyimpan secret di GitHub repository sebagai plain text.",
    "Gunakan health check, readiness, dan graceful shutdown.",
    "Sediakan rollback ke image sebelumnya.",
    "Lakukan database migration dengan strategi backward-compatible.",
    "Kubernetes menjadi opsi ekspansi, bukan prasyarat fase awal."
]:
    story.append(bullet(x))
story += [
    P("Kong dan Traefik memiliki peran berbeda: Traefik menangani domain routing dan TLS, sementara Kong mengelola API gateway policy. Hindari routing ganda yang tidak diperlukan.", "CalloutX"),
    PageBreak()
]

# Security
story += [
    P("8. Testing dan security architecture", "H1x"),
    P("Testing matrix", "H2x"),
    make_table(["Level", "Tools", "Target"], [
        ["Unit", "PHPUnit / Pest", "Laravel"],
        ["Unit", "JUnit 5", "Spring Boot"],
        ["Unit", "Pytest", "Python"],
        ["Unit", "Go testing", "Gin"],
        ["Unit", "Cargo test", "Rust"],
        ["Frontend", "Vitest", "React / Next.js"],
        ["Integration", "Testcontainers", "Database, broker, dependency."],
        ["Contract", "Pact / OpenAPI validation", "Service API compatibility."],
        ["E2E", "Playwright", "User journey."],
        ["API", "Newman", "API collections."],
        ["Security", "OWASP ZAP", "Web/API security testing."],
        ["Load", "k6", "Performance dan load testing."]
    ], [34*mm, 57*mm, 67*mm]),
    P("Centralized identity", "H2x")
]
for x in [
    "Gunakan OIDC provider terpusat, misalnya Keycloak.",
    "Gunakan OAuth 2.0 / OpenID Connect untuk aplikasi dan service sesuai flow.",
    "Access token berumur pendek; refresh token rotation untuk klien yang sesuai.",
    "RBAC untuk role dan permission; policy checks dilakukan pada domain service.",
    "Laravel Identity mengelola domain user, organization, role, dan kebijakan aplikasi, sedangkan provider OIDC menangani protokol identity.",
    "Validasi issuer, audience, expiry, signature, dan scopes."
]:
    story.append(bullet(x))
story += [
    P("API dan infrastructure security", "H2x")
]
for x in [
    "HTTPS wajib untuk komunikasi eksternal.",
    "Rate limiting, request validation, CORS policy, dan payload size limits.",
    "Webhook signature verification dan replay protection.",
    "Database hanya dapat diakses melalui private network.",
    "Container berjalan sebagai non-root bila memungkinkan.",
    "Secret management dan credential rotation.",
    "Dependency scanning, container image scanning, dan patch management.",
    "Audit logging untuk tindakan sensitif.",
    "Backup terenkripsi dan restore drills.",
    "Security testing mengikuti OWASP Top 10 dan threat modeling."
]:
    story.append(bullet(x))
story += [
    P("Security tidak selesai hanya dengan JWT. Setiap service harus memverifikasi authorization pada level resource dan tenant, bukan hanya memeriksa bahwa token valid.", "CalloutX"),
    PageBreak()
]

# Roadmap
story += [
    P("9. Roadmap implementasi 12 fase", "H1x"),
    P("Urutan dibuat agar setiap fase menghasilkan artefak yang dapat diuji. Seluruh teknologi tetap menjadi target blueprint, tetapi tidak harus dijalankan sekaligus pada mesin development atau production.", "Bodyx")
]
phases = [
    ("Fase 1 — Architecture Foundation", [
        "Tetapkan domain, service ownership, naming convention, API conventions.",
        "Setup GitHub hybrid repository, ADR, docs, dan issue templates.",
        "Setup Linux development environment dan Docker baseline."
    ], "Repository, architecture diagrams, ADR, service template conventions."),
    ("Fase 2 — Infrastructure Foundation", [
        "Siapkan PostgreSQL, MySQL, MongoDB, Redis, Elasticsearch, ClickHouse.",
        "Siapkan RabbitMQ, Kong, Traefik, Docker Compose profiles.",
        "Health checks, network isolation, persistent volumes, backup baseline."
    ], "Infrastructure stack teruji dan dapat dijalankan ulang."),
    ("Fase 3 — Identity & Organization", [
        "Setup OIDC provider / Keycloak.",
        "Bangun Laravel Identity dan Organization.",
        "Implementasikan user, role, permission, audit log, service authentication."
    ], "Centralized identity dan organization foundation."),
    ("Fase 4 — Corporate Website", [
        "Setup WordPress, theme, custom post types, content model.",
        "Bangun Careers, Contact, Partnership forms.",
        "Integrasikan WordPress melalui Go Gin ke HR dan CRM."
    ], "Corporate website terintegrasi dengan sistem internal."),
    ("Fase 5 — Enterprise Management", [
        "Bangun Laravel HR, CRM, Administration.",
        "Bangun React Admin Dashboard.",
        "Implementasikan role-based views dan admin API."
    ], "Sistem administrasi dan operasional internal."),
    ("Fase 6 — Commerce Platform", [
        "Bangun Catalog dengan NestJS dan customer portal dengan Next.js.",
        "Bangun Spring Boot Order, Inventory, Billing.",
        "Integrasikan payment sandbox dan alur order."
    ], "Alur katalog, checkout, order, inventory, dan billing."),
    ("Fase 7 — Go Integration Platform", [
        "Bangun Gin integration API, webhook management, search API.",
        "Tambah provider adapters, validation, retry, signature verification."
    ], "Pusat integrasi eksternal dan webhook."),
    ("Fase 8 — Rust Processing Platform", [
        "Bangun Tokio event processor dan realtime engine.",
        "Implementasikan RabbitMQ consumers, deduplication, backpressure.",
        "Benchmark dan dokumentasikan workload yang membutuhkan Rust."
    ], "Event processing dan realtime infrastructure."),
    ("Fase 9 — AI & Automation", [
        "Bangun FastAPI AI inference, ML prediction, recommendation.",
        "Bangun automation workflow dan analytics API.",
        "Versioning model dan evaluasi hasil."
    ], "AI dan automation yang menggunakan data bisnis."),
    ("Fase 10 — Search & Analytics", [
        "Bangun Elasticsearch indexing pipeline.",
        "Bangun ClickHouse event warehouse dan agregasi.",
        "Hubungkan analytics API dan dashboard."
    ], "Search dan business intelligence."),
    ("Fase 11 — Testing & Security", [
        "Unit, integration, contract, E2E, performance tests.",
        "Security scanning, OWASP ZAP, access review.",
        "Backup restore test, failure scenario, recovery test."
    ], "Quality reports dan security baseline."),
    ("Fase 12 — Production Deployment", [
        "GitHub Actions build, test, scan, release, deploy.",
        "GHCR, Linux VPS, HTTPS, monitoring, logging, tracing.",
        "Smoke test, rollback, release documentation."
    ], "Ekosistem online yang dapat diakses dan didemonstrasikan.")
]
for title, tasks, output in phases:
    story.append(P(title, "H2x"))
    for task in tasks:
        story.append(bullet(task))
    story.append(P("<b>Output:</b> " + escape(output), "Smallx"))
story += [PageBreak()]

# DoD, risks, milestone
story += [
    P("10. Definition of Done", "H1x"),
    P("Service hanya dinyatakan selesai jika seluruh kriteria berikut terpenuhi.", "Bodyx"),
    make_table(["Kriteria", "Syarat minimum"], [
        ["Source code", "Tersimpan, terstruktur, dan memiliki README."],
        ["Docker", "Dockerfile dan konfigurasi runtime."],
        ["API", "OpenAPI spec dan contoh request/response."],
        ["Database", "Ownership, migration, index, backup strategy."],
        ["Testing", "Unit test dan integration test yang relevan."],
        ["Security", "Authentication, authorization, validation, secret handling."],
        ["Monitoring", "Health check dan metrics."],
        ["Logging", "Structured logs dan correlation ID."],
        ["CI/CD", "Automated build, test, scan, release."],
        ["Documentation", "Setup, config, deployment, troubleshooting."]
    ], [39*mm, 119*mm]),
    P("11. Risiko dan pengendalian", "H1x"),
    make_table(["Risiko", "Pengendalian"], [
        ["Terlalu banyak service", "Implementasi bertahap; tetapkan domain boundaries dan service ownership."],
        ["Infrastruktur berat", "Docker Compose profiles; jalankan hanya komponen fase aktif."],
        ["Komunikasi kompleks", "OpenAPI, AsyncAPI, schema versioning, correlation ID."],
        ["Duplikasi data", "Source of truth per service; data turunan untuk search dan analytics."],
        ["Debugging sulit", "OpenTelemetry, centralized logs, metrics, trace IDs."],
        ["Deployment mahal", "Deploy workload sesuai kebutuhan; pisahkan staging dan production."],
        ["Data tidak konsisten", "Saga, transactional outbox, idempotency, compensating actions."],
        ["Beban operasional", "Automated backup, restore tests, patching, alerting, runbooks."]
    ], [43*mm, 115*mm]),
    P("12. Milestone pertama — Compastian Core Foundation", "H1x"),
    P("Milestone pertama berfokus pada fondasi yang akan dipakai semua service. Dashboard dan fitur bisnis bukan prioritas sebelum fondasi ini lulus.", "Bodyx"),
    make_table(["Checklist", "Deliverable"], [
        ["[ ]", "GitHub repository utama dan aturan hybrid repository."],
        ["[ ]", "Struktur folder dan service templates."],
        ["[ ]", "ARCHITECTURE.md, ROADMAP.md, TODO.md, ADR."],
        ["[ ]", "Docker Compose dan Linux development setup."],
        ["[ ]", "Enam database tersedia dengan persistent storage."],
        ["[ ]", "RabbitMQ dan messaging baseline."],
        ["[ ]", "Kong dan Traefik dengan routing dasar."],
        ["[ ]", "Monitoring, logging, dan health checks dasar."],
        ["[ ]", "GitHub Actions CI dasar."],
        ["[ ]", "OpenAPI / AsyncAPI / event contract conventions."]
    ], [18*mm, 140*mm]),
    P("Kriteria lulus milestone", "H2x"),
    P("Environment dapat dibuat dari dokumentasi, seluruh dependency foundation memiliki health check, data persisten setelah restart, secret tidak tersimpan di Git, pipeline CI berjalan, dan minimal satu contoh service dapat berkomunikasi melalui API serta RabbitMQ.", "CalloutX"),
    P("Rekomendasi urutan setelah milestone", "H2x"),
    P("Setelah Core Foundation lulus, mulai dari Identity Service dan Organization Service. Keduanya menjadi fondasi akses, user, dan struktur organisasi bagi WordPress integration, HR, CRM, dashboard, serta customer portal.", "Bodyx"),
    Spacer(1, 6*mm),
    HRFlowable(width="100%", thickness=0.7, color=HexColor("#D5DEE7")),
    Spacer(1, 4*mm),
    P("<b>Prinsip penutup:</b> Compastian Group harus menjadi satu ekosistem yang benar-benar berjalan, bukan kumpulan teknologi dalam diagram. Seluruh service wajib memiliki batas domain, kontrak, pengujian, dokumentasi, deployment, dan observability yang jelas.", "CalloutX"),
    P("Compastian Group • Final Architecture Blueprint • Version 1.0", "Smallx")
]

def add_page(canvas, doc):
    canvas.saveState()
    w, h = A4
    if doc.page > 1:
        canvas.setStrokeColor(HexColor("#D9E1E8"))
        canvas.setLineWidth(0.5)
        canvas.line(18*mm, h-14*mm, w-18*mm, h-14*mm)
        canvas.setFont("Helvetica", 7)
        canvas.setFillColor(HexColor("#657487"))
        canvas.drawString(18*mm, h-10.5*mm, "COMPASTIAN GROUP  |  FINAL ARCHITECTURE BLUEPRINT")
        canvas.drawRightString(w-18*mm, 10*mm, f"Halaman {doc.page}")
    canvas.restoreState()

doc = SimpleDocTemplate(
    out, pagesize=A4,
    rightMargin=18*mm, leftMargin=18*mm,
    topMargin=21*mm, bottomMargin=17*mm,
    title="Compastian Group - Final Architecture Blueprint",
    author="Compastian Group",
    subject="Enterprise Microservices and Polyglot Database Architecture"
)
doc.build(story, onFirstPage=add_page, onLaterPages=add_page)

print(f"PDF berhasil dibuat: {out}")
print(f"Ukuran file: {os.path.getsize(out):,} bytes")
