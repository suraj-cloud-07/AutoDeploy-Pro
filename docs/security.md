
# AutoDeploy Pro — Security Documentation

## 1. Overview

AutoDeploy Pro follows basic container and application security practices to reduce unnecessary privileges and protect sensitive configuration.

## 2. Non-Root Container Execution

The application runs using a dedicated Linux user named `appuser`.

Dockerfile configuration:

```dockerfile
RUN useradd --create-home --shell /usr/sbin/nologin appuser
USER appuser
```

Benefits:

- Avoids running the application as root.
- Reduces potential damage from application compromise.
- Separates application privileges from administrative privileges.

## 3. Linux Capability Restrictions

Docker Compose configuration:

```yaml
cap_drop:
  - ALL
```

All Linux capabilities are dropped to reduce the container's privileges.

## 4. Privilege Escalation Protection

Docker Compose configuration:

```yaml
security_opt:
  - no-new-privileges:true
```

This prevents processes inside the container from gaining additional privileges through privilege-escalation mechanisms.

## 5. Secret Management

The application uses environment variables for sensitive configuration.

The secret is stored in `.env`.

Security measures:

- Generate a random secret.
- Restrict `.env` permissions to 600.
- Add `.env` to `.gitignore`.
- Never publish secret values.
- Do not include secrets in screenshots or public logs.

## 6. Network Security

The Compose configuration publishes the application using:

```yaml
ports:
  - "127.0.0.1:8001:8000"
```

This restricts host access to localhost rather than exposing the application on all network interfaces.

## 7. Container Health Monitoring

The Dockerfile defines a health check using:

```dockerfile
HEALTHCHECK --interval=30s --timeout=5s --start-period=10s --retries=3
```

The health check verifies the application's `/health` endpoint.

## 8. Security Verification

The following commands can be used to inspect container security:

```bash
docker compose exec app whoami

docker inspect autodeploy-pro-app-1 \
--format='User: {{.Config.User}}'

docker inspect autodeploy-pro-app-1 \
--format='Security options: {{json .HostConfig.SecurityOpt}}'

docker inspect autodeploy-pro-app-1 \
--format='Dropped capabilities: {{json .HostConfig.CapDrop}}'
```

## 9. Future Security Improvements

Future milestones will introduce:

- Trivy container image scanning.
- Bandit Python security scanning.
- Checkov infrastructure-as-code scanning.
- Secret detection.
- Dependency vulnerability scanning.
- Kubernetes security policies and controls.
