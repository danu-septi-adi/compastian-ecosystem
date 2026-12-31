# Compastian Group — Clone / Update All 11 Public Ecosystem Repositories (Windows PowerShell)
$repos = @(
  "company-profile-wordpress-mysql",
  "customer-portal-nextjs-ts",
  "admin-dashboard-react-ts",
  "product-catalog-nestjs-mongodb",
  "ai-analytics-fastapi-clickhouse-redis",
  "integration-search-go-gin-elasticsearch-redis",
  "reporting-api-aspnet-core-postgresql",
  "erp-core-laravel-postgresql-mysql",
  "commerce-engine-springboot-postgresql-mysql",
  "event-realtime-rust-tokio-redis-clickhouse",
  "platform-infra-docker-kong-rabbitmq"
)

foreach ($r in $repos) {
  $url = "https://github.com/danu-septi-adi/$r.git"
  if (Test-Path $r) {
    Write-Host "Pulling $r ..."
    git -C $r pull origin main
  } else {
    Write-Host "Cloning $r ..."
    git clone $url $r
  }
}

Write-Host "Done! All 11 Compastian Group public repositories are ready." -ForegroundColor Green
