# Bootstrap shared Docker network for Compastian Group Microservices
docker network inspect compastian_mesh 2>$null | Out-Null
if ($LASTEXITCODE -ne 0) {
    docker network create compastian_mesh
    Write-Host "[OK] Created external Docker network: compastian_mesh"
} else {
    Write-Host "[OK] Network compastian_mesh already exists"
}
Write-Host "Now run: docker compose -f docker-compose.ecosystem.yml --profile core --profile data-polyglot up -d"
