
# AutoDeploy Pro — Kubernetes Deployment Guide

## 1. Overview

AutoDeploy Pro runs as a containerized Flask application inside a local Kubernetes cluster created using kind.

The deployment uses two replicas for availability and Traefik as the Gateway API implementation for HTTP traffic routing.

## 2. Architecture

The request flow is:

Client
  |
  v
Traefik Gateway
  |
  v
HTTPRoute
  |
  v
Kubernetes Service
  |
  v
AutoDeploy Pro Pods (2 replicas)
  |
  v
Flask Application

## 3. Technology Stack

- Kubernetes
- kind
- kubectl
- Docker
- Traefik
- Helm
- Gateway API
- Flask
- Gunicorn

## 4. Kubernetes Resources

### Deployment

File: `k8s/deployment.yaml`

- Runs two application replicas.
- Uses the locally loaded image `autodeploy-pro:1.0`.
- Uses readiness and liveness HTTP probes.
- Defines CPU and memory requests and limits.
- Runs as a non-root user.
- Drops Linux capabilities.
- Disables privilege escalation.
- Loads SECRET_KEY from a Kubernetes Secret.

### Service

File: `k8s/service.yaml`

A ClusterIP Service exposes the application internally on port 8000 and distributes traffic to matching pods.

### HTTPRoute

File: `k8s/httproute.yaml`

Routes HTTP requests for `autodeploy.local` through the Traefik Gateway to the application Service.

## 5. Secret Management

The application secret is stored in a Kubernetes Secret named:

`autodeploy-pro-secret`

The Deployment references the `SECRET_KEY` entry through `secretKeyRef`.

Create or update the Secret locally using the ignored `.env` file:

```bash
kubectl create secret generic autodeploy-pro-secret \
  --from-env-file=.env \
  --dry-run=client -o yaml | kubectl apply -f -
```

Never commit `.env` or expose secret values in logs, screenshots, or GitHub.

## 6. Traefik Installation

Gateway API standard CRDs are installed before Traefik.

Traefik is installed using Helm and the configuration in `traefik-values.yaml`.

The local setup uses a ClusterIP service and an HTTP Gateway listener.

## 7. Deployment Commands

Load the local Docker image into kind:

```bash
kind load docker-image autodeploy-pro:1.0 \
  --name autodeploy-pro
```

Apply Kubernetes resources:

```bash
kubectl apply -f k8s/deployment.yaml
kubectl apply -f k8s/service.yaml
kubectl apply -f k8s/httproute.yaml
```

Check the rollout:

```bash
kubectl rollout status deployment/autodeploy-pro
```

Check pods and services:

```bash
kubectl get pods -l app=autodeploy-pro
kubectl get service autodeploy-pro
kubectl get httproute autodeploy-pro
```

## 8. Local Gateway Testing

Start port forwarding in a separate terminal:

```bash
kubectl port-forward -n traefik service/traefik 8082:80
```

Test the application from another terminal:

```bash
curl -H "Host: autodeploy.local" \
  http://127.0.0.1:8082/
```

Health check:

```bash
curl -H "Host: autodeploy.local" \
  http://127.0.0.1:8082/health
```

Metrics:

```bash
curl -H "Host: autodeploy.local" \
  http://127.0.0.1:8082/metrics
```

## 9. Troubleshooting

### Pods are not ready

```bash
kubectl describe pods -l app=autodeploy-pro
kubectl logs deployment/autodeploy-pro
```

### Deployment rollout problems

```bash
kubectl rollout status deployment/autodeploy-pro
kubectl rollout history deployment/autodeploy-pro
```

### Gateway routing problems

```bash
kubectl get gateway -n traefik
kubectl describe gateway traefik-gateway -n traefik
kubectl describe httproute autodeploy-pro
```

### Port 8082 is already in use

An existing port-forward may already be running. Reuse that terminal instead of starting another process.

## 10. Security and Resource Controls

- Non-root container execution.
- Linux capabilities dropped.
- Privilege escalation disabled.
- Kubernetes Secret for the application key.
- CPU and memory resource requests and limits.
- Readiness and liveness probes.

## 11. Current Status

The local Kubernetes deployment has been verified:

- Two replicas available.
- Both pods running and ready.
- Secret reference configured.
- Traefik Gateway programmed.
- HTTPRoute accepted.
- Application health endpoint returning HTTP 200.

This environment is a local kind cluster, not a public production deployment.
