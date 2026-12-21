
# AutoDeploy Pro — Troubleshooting Guide

## 1. Docker Container Not Starting

**Symptoms:**
- Container exits immediately.
- Application is unavailable.

**Diagnosis:**

```bash
docker compose ps
docker compose logs app
```

**Possible solutions:**
- Check application startup errors.
- Verify Docker image exists.
- Check the Compose configuration.
- Rebuild the image if application files changed.

```bash
# Rebuild the Docker image
docker build --no-cache -t autodeploy-pro:1.0 .

# Recreate the application container
docker compose up -d --force-recreate
```

## 2. Port Already in Use

**Symptoms:**
- Docker reports a port binding error.

**Diagnosis:**

```bash
sudo ss -ltnp | grep 8001
```

**Solution:**

Stop the conflicting service or change the host port in `compose.yaml`.

## 3. Health Check Failing

**Symptoms:**
- Container reports unhealthy.

**Diagnosis:**

```bash
docker compose ps
docker inspect autodeploy-pro-app-1
docker compose logs app
```

**Solution:**

Verify that the `/health` endpoint returns HTTP 200 and that the application listens on port 8000 inside the container.

## 4. Application Returns HTTP 500

**Diagnosis:**

```bash
docker compose logs -f app
```

**Possible solutions:**
- Check application logs.
- Verify environment variables.
- Check Flask route implementation.
- Confirm required dependencies are installed.

## 5. Docker Build Failure

**Diagnosis:**

```bash
docker build -t autodeploy-pro:1.0 .
```

**Possible solutions:**
- Verify Dockerfile syntax.
- Check requirements.txt.
- Confirm application files exist.
- Review Docker build output.

## 6. Docker Daemon Connection Error

**Diagnosis:**

```bash
docker info
```

**Solution:**

Ensure Docker Desktop is running and WSL2 integration is enabled for your Ubuntu distribution.

## 7. Container Permission Issues

**Diagnosis:**

```bash
docker compose exec app whoami
docker compose logs app
```

**Solution:**

Verify file ownership and ensure the application has permission to access the required files.

## 8. Useful Diagnostic Commands

```bash
docker compose ps
docker compose logs app
docker compose config --quiet
docker image ls
docker container ls -a
docker inspect autodeploy-pro-app-1
```

## 9. Security Reminder

Do not expose secrets in public logs or screenshots.

Never commit `.env` files or other sensitive credentials to Git.

## 10. Docker Rebuild Reference

The following screenshot documents the Docker image rebuild and container recreation commands.

![Docker Rebuild Instructions](docker-rebuild-instructions.png)