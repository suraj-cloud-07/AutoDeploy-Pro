# AutoDeploy Pro — AWS EC2 Deployment Guide

**Deployment date:** 29 December 2026
**Project:** AutoDeploy Pro
**Environment:** AWS EC2 — Development

## 1. Overview

This document describes the deployment of AutoDeploy Pro on AWS EC2 using Docker, Docker Compose, Nginx, DuckDNS and Let's Encrypt.

The deployment demonstrates a containerized Flask application running on a cloud virtual machine with HTTPS, reverse proxying, health checks, security controls and automated certificate renewal.

## 2. Infrastructure

| Component | Configuration |
|---|---|
| Cloud provider | AWS |
| Region | ap-southeast-2 (Sydney) |
| Compute | EC2 t3.micro |
| Operating system | Ubuntu 24.04 LTS |
| Root storage | 8 GB encrypted gp3 |
| Application | Flask |
| Application server | Gunicorn |
| Container runtime | Docker |
| Reverse proxy | Nginx |
| DNS | DuckDNS |
| TLS certificate | Let's Encrypt |

## 3. Architecture

```text
                         Internet
                            |
                            v
              autodeploy-pro.duckdns.org
                            |
                            v
                     AWS EC2 Instance
                     Ubuntu 24.04 LTS
                            |
                            v
                       Docker Engine
                            |
                            v
                     Nginx Reverse Proxy
                       /             \
                      /               \
                 HTTP :80           HTTPS :443
                    |                  |
                    v                  v
              Redirect to HTTPS   TLS termination
                                       |
                                       v
                               Request filtering
                                /           \
                               /             \
                         /metrics          Other routes
                             |                 |
                             v                 v
                         HTTP 404       Flask / Gunicorn
                                             :8000
                                                |
                                                v
                                        Application routes
                                          /          \
                                         /            \
                                      /health        /
```

The Flask container is not directly exposed to the public internet. Nginx forwards permitted application requests through the internal Docker network.

Requests to `/metrics` are blocked at the Nginx layer and return HTTP 404.

## 4. Application Deployment

The repository was cloned onto the EC2 instance:

```bash
git clone --depth 1 https://github.com/suraj-cloud-07/AutoDeploy-Pro.git
cd AutoDeploy-Pro
```

A production environment file was created locally on the server.

The `SECRET_KEY` was generated using OpenSSL and stored in `.env` with restricted file permissions.

The environment file is excluded from Git.

The production deployment uses a separate Compose file:

```bash
sudo docker compose -f compose.prod.yaml up -d --build
```

The application runs with:

- One Gunicorn worker.
- A 256 MB memory limit.
- A 0.75 CPU limit.
- Non-root container execution.
- Dropped Linux capabilities.
- No-new-privileges security option.
- Docker health checks.

## 5. Nginx Reverse Proxy

Nginx acts as the public entry point.

Responsibilities include:

- Accepting HTTP and HTTPS traffic.
- Redirecting HTTP requests to HTTPS.
- Terminating TLS connections.
- Forwarding requests to Flask.
- Keeping the application's internal port private.
- Blocking public access to `/metrics`.
- Serving Let's Encrypt HTTP-01 challenge files.

Application endpoints:

| Endpoint | Purpose |
|---|---|
| `/` | Application information |
| `/health` | Application health status |
| `/metrics` | Blocked at the public Nginx layer |

## 6. DNS and HTTPS

The DuckDNS hostname:

`autodeploy-pro.duckdns.org`

Let's Encrypt issued a TLS certificate for this hostname.

Certbot stores certificate material under:

`certbot/conf/`

The Nginx container mounts the certificate directory read-only.

Certificate verification:

- Issuer: Let's Encrypt
- Subject: autodeploy-pro.duckdns.org
- Verified expiration: 29 March 2027

HTTP requests are redirected to HTTPS.

## 7. Certificate Renewal

A renewal script is installed at:

`/usr/local/bin/autodeploy-cert-renew.sh`

It performs the following tasks:

1. Runs Certbot renewal.
2. Reloads Nginx after a successful renewal check.
3. Reports completion.

The script is scheduled through the root crontab:

```cron
0 3 * * * /usr/local/bin/autodeploy-cert-renew.sh >> /var/log/autodeploy-cert-renew.log 2>&1
```

The EC2 server uses UTC. The renewal check runs daily at 03:00 UTC (08:30 IST).

Certbot only renews the certificate when it becomes eligible; the daily check does not issue a new certificate every day.

A dry-run renewal test completed successfully.

Renewal output is recorded in:

`/var/log/autodeploy-cert-renew.log`

## 8. Security Measures

- Flask is not published directly to the host.
- Nginx is the public application entry point.
- HTTP traffic is redirected to HTTPS.
- TLS 1.2 and TLS 1.3 are enabled.
- Public `/metrics` requests return HTTP 404.
- The application runs as a non-root user.
- Container Linux capabilities are dropped.
- No-new-privileges is enabled.
- The application secret is stored outside Git.
- Certbot certificate files are excluded from Git.
- SSH access is restricted through the EC2 security group's source CIDR rules. Verify that only the administrator's current public IP is authorized and remove obsolete rules.

## 9. Verification

The following checks were performed successfully.

### Application homepage

```bash
curl -i https://autodeploy-pro.duckdns.org/
```

Expected: HTTP 200 OK.

### Health endpoint

```bash
curl -i https://autodeploy-pro.duckdns.org/health
```

Expected: HTTP 200 OK.

### HTTP redirection

```bash
curl -I http://autodeploy-pro.duckdns.org/
```

Expected: HTTP 301 redirect to HTTPS.

### Metrics protection

```bash
curl -I https://autodeploy-pro.duckdns.org/metrics
```

Expected: HTTP 404 Not Found.

### Nginx validation

```bash
sudo docker exec autodeploy-pro-nginx nginx -t
```

Expected: syntax is OK and test is successful.

### Certificate inspection

```bash
echo | openssl s_client \
  -servername autodeploy-pro.duckdns.org \
  -connect autodeploy-pro.duckdns.org:443 2>/dev/null \
  | openssl x509 -noout -subject -issuer -dates
```

## 10. Cost and Resource Management

The following are approximate planning estimates, not guaranteed AWS charges:

| Resource | Approximate monthly cost |
|---|---:|
| EC2 t3.micro | $9.50 |
| Public IPv4 | $3.60 |
| 8 GB gp3 storage | $0.65–$0.80 |
| **Estimated total** | **Approximately $14** |

Actual charges may vary based on usage, region, data transfer, taxes and applicable credits.

Important considerations:

- A stopped EC2 instance can still incur EBS storage charges.
- Public IPv4 addresses can incur charges.
- Data transfer and other services may add costs.
- AWS credits should not be assumed to cover every charge.

After completing the deployment demonstration and collecting documentation evidence:

1. Review AWS Billing and Cost Explorer.
2. Inspect Terraform state and the planned destruction.
3. Confirm the resources that will be removed.
4. Obtain approval before destroying the EC2 deployment.
5. Verify that the instance and its root volume have been removed.

Do not remove shared VPC, security group, key pair or resources belonging to other projects.

## 11. Limitations

- The deployment uses a small EC2 instance intended for a portfolio demonstration.
- Prometheus, Grafana and Kubernetes remain local learning environments.
- The DuckDNS hostname depends on the public IP address remaining current.
- Certificate renewal requires the renewal script, cron job, DNS and HTTP challenge path to remain functional.
- The deployment is not a substitute for a fully redundant production architecture.

## 12. Project Outcome

AutoDeploy Pro demonstrates practical experience with:

- AWS EC2 infrastructure.
- Terraform infrastructure as code.
- Linux server administration.
- Docker and Docker Compose.
- Flask application deployment.
- Nginx reverse proxy configuration.
- DNS configuration.
- HTTPS and TLS certificates.
- Automated certificate renewal.
- Container security.
- Application health verification.
- Cloud cost awareness and cleanup.
