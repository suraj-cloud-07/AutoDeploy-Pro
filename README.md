# AutoDeploy Pro

**An end-to-end Cloud and DevOps automation project demonstrating containerization, Kubernetes deployment, CI/CD, DevSecOps, Infrastructure as Code, and monitoring.**

## Project Overview

AutoDeploy Pro is a production-oriented DevOps portfolio project designed to demonstrate how modern applications are built, containerized, tested, secured, deployed, and monitored.

The project uses a Python Flask application as its foundation and progressively integrates industry-standard DevOps tools and practices.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python and Flask | Application development |
| Gunicorn | Production WSGI server |
| Docker | Containerization |
| Docker Compose | Local container orchestration |
| Kubernetes (kind) | Container orchestration |
| Helm | Kubernetes package management |
| GitHub Actions | CI/CD automation |
| GitHub Container Registry | Container image storage |
| Trivy | Vulnerability scanning |
| Bandit | Python security analysis |
| Checkov | Infrastructure security scanning |
| Terraform | Infrastructure as Code |
| Prometheus and Grafana | Monitoring and visualization |
| AWS | Cloud deployment (planned) |

## Current Features

- Flask application with structured configuration.
- Production-ready Gunicorn server.
- Health-check endpoint.
- Prometheus metrics endpoint.
- Automated application tests using Pytest.
- 100% application test coverage at the current milestone.
- Docker image with a non-root application user.
- Docker health check.
- Docker Compose deployment.
- Environment-based secret configuration.
- Security-conscious container settings.
- Project architecture and troubleshooting documentation.

## API Endpoints

| Endpoint | Description |
|---|---|
| `/` | Application information |
| `/health` | Application health status |
| `/metrics` | Prometheus metrics |

## Run Locally

### 1. Clone the repository

```bash
git clone https://github.com/suraj-cloud-07/AutoDeploy-Pro.git
cd AutoDeploy-Pro
```

### 2. Create a virtual environment

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements-dev.txt
```

### 4. Run application tests

```bash
pytest -v --cov=app --cov-report=term-missing
```

### 5. Build the Docker image

```bash
docker build -t autodeploy-pro:1.0 .
```

### 6. Configure the environment

Create a local `.env` file containing a generated secret:

```bash
python -c "import secrets; print('SECRET_KEY=' + secrets.token_hex(32))" > .env
chmod 600 .env
```

### 7. Start with Docker Compose

```bash
docker compose up -d
```

### 8. Verify application health

```bash
docker compose ps
curl http://127.0.0.1:8001/health
```

### 9. Stop the application

```bash
docker compose down
```

## Security Practices

- Non-root Docker container execution.
- Dropped Linux capabilities.
- No-new-privileges security option.
- Environment-based secret management.
- `.env` excluded from Git.
- `.dockerignore` reduces unnecessary build context.
- Container health checks.

## Project Architecture

The application currently follows this deployment flow:

```text
Developer
    |
    v
Python Flask Application
    |
    v
Gunicorn WSGI Server
    |
    v
Docker Container
    |
    v
Docker Compose
    |
    v
Local Application
```

The architecture will expand as Kubernetes, CI/CD, security scanning, infrastructure automation, and monitoring are implemented.

## Project Roadmap

- [x] Milestone 1: Flask application foundation
- [x] Docker containerization
- [x] Docker Compose deployment
- [x] Initial GitHub publication
- [ ] Milestone 2: Kubernetes deployment using kind
- [ ] Milestone 3: Kubernetes Ingress and Helm
- [ ] Milestone 4: GitHub Actions CI pipeline
- [ ] Milestone 5: Automated deployment and container registry
- [ ] Milestone 6: DevSecOps integration
- [ ] Milestone 7: Prometheus and Grafana monitoring
- [ ] Milestone 8: Terraform and AWS deployment
- [ ] Milestone 9: Reliability and troubleshooting
- [ ] Milestone 10: Final documentation and demonstration

## Project Goals

The goal is to build a practical, secure, automated deployment platform while developing hands-on skills in:

- Linux administration
- Docker and containerization
- Kubernetes
- CI/CD pipelines
- Cloud infrastructure
- Infrastructure as Code
- DevSecOps
- Monitoring and observability

## Author

**Suraj Barla**

GitHub: https://github.com/suraj-cloud-07

Project Repository: https://github.com/suraj-cloud-07/AutoDeploy-Pro