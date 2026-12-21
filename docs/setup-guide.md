
# AutoDeploy Pro — Setup and Deployment Guide

## 1. Prerequisites

Install the following tools:

- Ubuntu Linux or WSL2
- Python 3.14+
- Git
- Docker
- Docker Compose
- Visual Studio Code (optional)

## 2. Clone the Repository

```bash
git clone <YOUR_GITHUB_REPOSITORY_URL>
cd AutoDeploy-Pro
```

## 3. Create a Python Virtual Environment

```bash
python3 -m venv .venv
source .venv/bin/activate
```

## 4. Install Dependencies

```bash
pip install --upgrade pip
pip install -r requirements-dev.txt
```

## 5. Run Automated Tests

```bash
pytest -v
```

Run tests with coverage:

```bash
pytest --cov=app --cov-report=term-missing
```

## 6. Configure Environment Variables

Create a secure environment file:

```bash
python -c "import secrets; print('SECRET_KEY=' + secrets.token_hex(32))" > .env
chmod 600 .env
```

The `.env` file must never be committed to Git.

Never share the contents of `.env` in screenshots, terminal logs, or public repositories.

## 7. Build the Docker Image

```bash
docker build -t autodeploy-pro:1.0 .
```

## 8. Start the Application Using Docker Compose

Validate the configuration:

```bash
docker compose config --quiet
```

Start the application:

```bash
docker compose up -d
```

Check container status:

```bash
docker compose ps
```

## 9. Test Application Endpoints

Home endpoint:

```bash
curl http://127.0.0.1:8001/
```

Health endpoint:

```bash
curl http://127.0.0.1:8001/health
```

Metrics endpoint:

```bash
curl http://127.0.0.1:8001/metrics
```

## 10. Inspect Application Logs

```bash
docker compose logs
```

Follow logs continuously:

```bash
docker compose logs -f
```

## 11. Verify Container Security

Check the running user:

```bash
docker compose exec app whoami
```

Expected output:

```text
appuser
```

## 12. Stop the Application

```bash
docker compose down
```

This stops and removes the Compose container and network. It does not delete the Docker image or `.env` file.

## 13. Troubleshooting

### Container is unhealthy

```bash
docker compose ps
docker compose logs
```

Check whether the `/health` endpoint is responding.

### Port already in use

Check the port:

```bash
sudo ss -ltnp | grep 8001
```

Stop the process using the port or choose another available host port.

### Docker daemon connection error

Check Docker:

```bash
docker info
```

Make sure Docker Desktop or the Docker Engine is running.

## 14. Security Notes

- Never commit `.env`.
- Use strong, randomly generated secrets.
- Run the application as a non-root user.
- Keep Docker images and dependencies updated.
- Restrict exposed ports to the required interfaces.
