
# AutoDeploy Pro — Application Architecture

## 1. Project Overview

AutoDeploy Pro is a Cloud and DevOps automation project designed to demonstrate modern application deployment, containerization, CI/CD, security, and monitoring practices.

The application uses Python Flask and Gunicorn. Docker packages the application into a container, while Docker Compose manages the local deployment.

## 2. Technology Stack

| Technology | Purpose |
|---|---|
| Python | Application programming language |
| Flask | Web application framework |
| Gunicorn | Production WSGI server |
| Docker | Application containerization |
| Docker Compose | Container lifecycle management |
| Prometheus Client | Application metrics |
| Pytest | Automated testing |
| Git | Version control |
| GitHub | Source code hosting and CI/CD |

## 3. Application Architecture

```mermaid
flowchart TD
    A[Developer] --> B[Git Repository]
    B --> C[Flask Application]
    C --> D[Gunicorn WSGI Server]
    D --> E[Docker Image]
    E --> F[Docker Compose]
    F --> G[Application Container]
    G --> H[Home API]
    G --> I[Health API]
    G --> J[Metrics API]
```

## 4. Request Flow

1. A user sends an HTTP request to the application.
2. Docker Compose exposes the application on localhost port 8001.
3. Gunicorn receives the request.
4. Gunicorn forwards the request to the Flask application.
5. Flask processes the request using the appropriate route.
6. The application returns a JSON response.

## 5. Application Endpoints

| Endpoint | Purpose |
|---|---|
| `/` | Application information |
| `/health` | Application health status |
| `/metrics` | Prometheus-compatible metrics |

## 6. Container Security

The application uses the following security measures:

- Runs as a non-root user named `appuser`.
- Drops all Linux capabilities.
- Enables `no-new-privileges`.
- Uses environment variables for configuration.
- Keeps the `.env` file out of Git.
- Restricts the published application port to localhost.

## 7. Deployment Configuration

- Docker image: `autodeploy-pro:1.0`
- Container orchestration: Docker Compose
- Host address: `127.0.0.1`
- Host port: `8001`
- Container port: `8000`
- Application server: Gunicorn
- Worker count: 2

## 8. Health Monitoring

Docker uses the application's `/health` endpoint to determine whether the container is healthy.

The `/metrics` endpoint exposes application and Python process metrics in Prometheus format.

## 9. Future Architecture Enhancements

The next milestones will introduce:

- Kubernetes deployment using kind.
- Kubernetes Services and Ingress.
- Helm charts.
- GitHub Actions CI/CD.
- GitHub Container Registry.
- DevSecOps scanning.
- Prometheus and Grafana monitoring.
- Terraform infrastructure automation.
