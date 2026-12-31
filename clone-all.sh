#!/usr/bin/env bash
set -euo pipefail

REPOS=(
  "company-profile-wordpress-mysql"
  "customer-portal-nextjs-ts"
  "admin-dashboard-react-ts"
  "product-catalog-nestjs-mongodb"
  "ai-analytics-fastapi-clickhouse-redis"
  "integration-search-go-gin-elasticsearch-redis"
  "reporting-api-aspnet-core-postgresql"
  "erp-core-laravel-postgresql-mysql"
  "commerce-engine-springboot-postgresql-mysql"
  "event-realtime-rust-tokio-redis-clickhouse"
  "platform-infra-docker-kong-rabbitmq"
)

for r in "${REPOS[@]}"; do
  url="https://github.com/danu-septi-adi/${r}.git"
  if [ -d "$r" ]; then
    echo "Pulling $r ..."
    git -C "$r" pull origin main
  else
    echo "Cloning $r ..."
    git clone "$url" "$r"
  fi
done

echo "Done! All 11 Compastian Group public repositories are ready."
