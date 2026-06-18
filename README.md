# FastAPI Production Template

Production-grade FastAPI setup with Redis, Docker, CI/CD, and health checks.

## Stack
- FastAPI + Uvicorn
- Redis (async)
- Docker + Docker Compose
- GitHub Actions CI/CD
- Health checks for ECS/K8s

## Run
```bash
docker-compose up --build
```

## Endpoints
- `GET /` — API info
- `GET /health` — Health check for load balancers
- `GET /docs` — OpenAPI docs

## Production Patterns
- Async Redis connection pooling via lifespan
- Structured health checks
- Docker healthcheck + CI/CD
- CORS middleware
