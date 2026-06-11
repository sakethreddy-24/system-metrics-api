# System Metrics API

![CI Pipeline](https://github.com/sakethreddy-24/system-metrics-api/actions/workflows/ci.yml/badge.svg)

A production-grade containerized REST API that exposes real-time system metrics — CPU, memory, disk — as JSON endpoints. Built with Flask, Docker multi-stage builds, and a full GitHub Actions CI/CD pipeline.

## Architecture
GitHub Push → CI Pipeline → Tests → Docker Build → Trivy Scan → Docker Hub

## Quick start

```bash
docker pull sakethreddy-24/system-metrics-api:latest
docker run -p 5000:5000 sakethreddy-24/system-metrics-api:latest
```

## Local development

```bash
git clone https://github.com/sakethreddy-24/system-metrics-api.git
cd system-metrics-api
docker compose up --build
```

## API Endpoints

| Endpoint | Description |
|----------|-------------|
| GET / | Service info |
| GET /health | Health check with degradation detection |
| GET /metrics | Full system metrics |
| GET /metrics/cpu | CPU usage and core info |
| GET /metrics/memory | RAM and swap usage |
| GET /metrics/disk | Disk partitions and usage |
| GET /info | Container and host info |

## CI/CD Pipeline

Every push to main:
1. Runs 7 automated tests with pytest
2. Builds optimized multi-stage Docker image
3. Scans for vulnerabilities with Trivy
4. Pushes to Docker Hub with SHA and latest tags

## Skills demonstrated
- Multi-stage Docker builds (production-optimized)
- Non-root container user
- Docker health checks
- Docker Compose for local development
- GitHub Actions CI/CD pipeline
- Container vulnerability scanning (Trivy)
- Automated testing (pytest)
- Conventional commits
