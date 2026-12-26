
# AutoDeploy Pro - Monitoring & Observability

## Overview

AutoDeploy Pro uses Prometheus and Grafana for local application monitoring and observability.

Prometheus collects application metrics, while Grafana visualizes metrics through dashboards and evaluates alert rules.

## Architecture

```text
Flask Application (v1.4)
       |
       | /metrics
       v
   Prometheus
       |
       | PromQL
       v
    Grafana
       |
       v
Dashboards and Alerts
```

## Components

### Prometheus

- Scrapes configured monitoring targets every 15 seconds.
- Monitors the Prometheus server itself.
- Collects application metrics from the Flask application.
- Stores time-series monitoring data.
- Exposes its web interface on localhost:9090.

### Grafana

- Uses Prometheus as its data source.
- Provides application monitoring dashboards.
- Evaluates application availability alert rules.
- Exposes its web interface on localhost:3000.

## Application Metrics

The Flask application exposes custom Prometheus metrics through the `/metrics` endpoint.

| Metric | Type | Description |
|---|---|---|
| autodeploy_http_requests_total | Counter | HTTP requests grouped by method, endpoint and status |
| autodeploy_http_request_duration_seconds | Histogram | HTTP request processing duration |
| autodeploy_http_requests_in_progress | Gauge | Requests currently being processed |

The default Python process metrics also expose CPU time, resident memory, garbage collection and other runtime information.

## Prometheus Configuration

Configuration file:

`monitoring/prometheus/prometheus.yml`

Scrape interval: 15 seconds.

Configured jobs:

- `prometheus`
- `autodeploy-pro`

The application target points to the main Docker Compose application service at `app:8000`.

Prometheus collects application metrics through:

`http://app:8000/metrics`

## Grafana Data Source

Provisioning configuration:

`monitoring/grafana/provisioning/datasources/prometheus.yml`

Datasource details:

- Name: Prometheus
- Type: Prometheus
- Access: Proxy
- URL: `http://prometheus:9090`
- Default datasource: Yes
- Editable: No

## Grafana Dashboard

Dashboard name:

`AutoDeploy Pro - Monitoring & Observability`

Panels include:

- Application Availability
- HTTP Request Rate
- Application CPU Usage
- Application Memory Usage
- Total HTTP Requests
- Average HTTP Request Latency
- HTTP 4xx Error Rate
- HTTP 5xx Error Rate

These panels provide visibility into application availability, traffic, resource consumption, request performance and HTTP errors.

## Alerting

Alert rule:

`AutoDeploy Pro Application Down`

Prometheus expression:

```promql
up{job="autodeploy-pro"}
```

Condition: Value below 1.

Evaluation interval: 30 seconds.

Pending period: 1 minute.

The alert monitors the main AutoDeploy Pro application through Prometheus.

The alert was tested by stopping the application container and verifying that Grafana entered the Firing state.

The application container was restarted, Prometheus detected recovery, and Grafana returned the alert to Normal.

The alert currently evaluates state in Grafana. No external notification contact point is configured, so email or other external notifications are not enabled.

## Local Access

| Service | URL |
|---|---|
| Application | http://localhost:8001 |
| Prometheus | http://localhost:9090 |
| Grafana | http://localhost:3000 |

## Validation

The following checks were completed during this monitoring milestone:

- 11 automated tests passed.
- 100% application code coverage in the recorded test run.
- Bandit reported no security issues.
- Prometheus configuration validated with promtool.
- Application health endpoint returned HTTP 200.
- Application metrics endpoint verified.
- Custom request counter verified.
- Request latency histogram verified.
- In-progress request Gauge verified.
- Prometheus application target verified as UP.
- Prometheus self-monitoring target verified as UP.
- Grafana dashboard configured and saved.
- Grafana alert firing and recovery verified.
- Main application successfully deployed using image `autodeploy-pro:1.4`.

## Security and Cost

- Application, Prometheus and Grafana ports bind to localhost.
- Grafana administrator password is supplied through `.env`.
- `.env` is excluded from Git and must never be committed.
- Monitoring services run locally using Docker Compose.
- No AWS resources are required for this monitoring milestone.

## Known Limitations

The Python Prometheus metrics currently use the default process-local registry.

Gunicorn runs multiple worker processes. The custom Counter, Histogram and Gauge metrics are not configured for Prometheus multiprocess aggregation.

Consequently, metrics exposed by individual workers should not be treated as reliable aggregated application-wide measurements.

Production deployment should configure and validate Prometheus multiprocess support before relying on aggregate worker-level measurements.

The current monitoring setup is intended for local development and portfolio demonstration. Production monitoring should additionally include validated multiprocess metrics, external alert notifications, persistent monitoring storage and appropriate access controls.
