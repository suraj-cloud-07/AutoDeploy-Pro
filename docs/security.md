
# AutoDeploy Pro — Security

## 1. Security Overview

AutoDeploy Pro uses a layered security approach covering application
code, container images, secrets, and Kubernetes deployment settings.

Security tools:

- Bandit — Python static security analysis.
- Gitleaks — Git secret detection.
- Trivy — Container OS and dependency vulnerability scanning.
- Kubernetes securityContext — Non-root execution and restricted privileges.

## 2. Container Hardening

The production Docker image uses Python 3.14 Alpine.

Implemented controls:

- Alpine OS packages updated during image build.
- Application runs as the non-root `appuser`.
- pip and setuptools removed from the final runtime image.
- Python bytecode generation disabled.
- Application runs using Gunicorn.
- Docker health check configured.
- Only the application files and runtime dependencies are copied into the image.

The application runtime was tested after removing pip and setuptools.

## 3. Application Security

Bandit scans the application source code:

```bash
bandit -r app -ll
```

Latest local result:

- No issues identified.
- 90 lines scanned.

## 4. Secret Detection

Gitleaks scans Git history:

```bash
docker run --rm \
  -v "$PWD:/path" \
  ghcr.io/gitleaks/gitleaks:latest \
  git /path
```

Latest local result:

- 4 commits scanned.
- No leaks found.

## 5. Container Vulnerability Scanning

Trivy scans the built Docker image:

```bash
docker run --rm \
  -v /var/run/docker.sock:/var/run/docker.sock \
  aquasec/trivy@sha256:6c905f47039ccead7e05e9c452b9a880e02d5a410d7eb6b70fa71fd9f7f54a36 \
  image \
  --scanners vuln \
  --severity HIGH,CRITICAL \
  --exit-code 1 \
  autodeploy-pro:1.3
```

Latest verified result for `autodeploy-pro:1.3`:

- Alpine OS: 0 HIGH/CRITICAL findings.
- Python dependencies: 0 HIGH/CRITICAL findings.
- Total HIGH findings: 0.
- Total CRITICAL findings: 0.

The CI workflow pins the Trivy scanner image by digest to improve
scanner reproducibility.

## 6. Kubernetes Security

The Helm deployment applies the following security controls:

- Runs as a non-root user.
- Uses UID and GID 1000.
- Disables privilege escalation.
- Drops all Linux capabilities.
- Defines CPU and memory requests and limits.
- Uses readiness and liveness probes.

## 7. CI Security Gates

GitHub Actions runs four jobs:

1. Python application tests and Bandit.
2. Helm lint and template validation.
3. Gitleaks secret detection.
4. Trivy container vulnerability scanning.

The Trivy job fails when HIGH or CRITICAL vulnerabilities are detected.

## 8. Verification Results

Latest local verification:

| Check | Result |
|---|---|
| Pytest | 7 passed |
| Code coverage | 100% |
| Bandit | No issues |
| Gitleaks | No leaks found |
| Helm lint | Passed |
| Trivy HIGH findings | 0 |
| Trivy CRITICAL findings | 0 |
| Container user | appuser |
| Runtime health check | Healthy |

These results describe the tested image and project state at the time
of verification. They do not guarantee that future dependency or base
image updates will remain vulnerability-free.

## 9. Security Maintenance

Before publishing a new image:

1. Rebuild the Docker image.
2. Run the application tests.
3. Run Bandit.
4. Run Gitleaks.
5. Run Trivy.
6. Validate Helm templates.
7. Review security findings and update dependencies where appropriate.

Do not suppress vulnerability findings without investigation and
documented justification.
