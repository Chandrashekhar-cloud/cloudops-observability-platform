# CloudOps Observability Platform 

![Docker](https://img.shields.io/badge/Docker-Containerized-2496ED?logo=docker&logoColor=white)
![Prometheus](https://img.shields.io/badge/Prometheus-Monitoring-E6522C?logo=prometheus&logoColor=white)
![Grafana](https://img.shields.io/badge/Grafana-Dashboards-F46800?logo=grafana&logoColor=white)
![Loki](https://img.shields.io/badge/Loki-Logging-0A0A0A)
![Alertmanager](https://img.shields.io/badge/Alertmanager-Alerts-E6522C)
![Status](https://img.shields.io/badge/Status-Complete-success)


A containerized observability stack for monitoring a Flask application and Linux infrastructure using **Prometheus, Grafana, Loki, Promtail, Alertmanager, and Node Exporter**.

**Repository:** [cloudops-observability-platform](https://github.com/Chandrashekhar-cloud/cloudops-observability-platform)

---

## Table of Contents

- [Project Overview](#project-overview)
- [Objectives](#objectives)
- [Architecture](#architecture)
- [Technology Stack](#technology-stack)
- [Services and Responsibilities](#services-and-responsibilities)
- [Application Endpoints](#application-endpoints)
- [Metrics and Monitoring](#metrics-and-monitoring)
- [Alerting](#alerting)
- [Logging](#logging)
- [Grafana Dashboard](#grafana-dashboard)
- [Prerequisites](#prerequisites)
- [Run the Project Locally](#run-the-project-locally)
- [Access the Services](#access-the-services)
- [Validation and Testing](#validation-and-testing)
- [AWS EC2 Deployment](#aws-ec2-deployment)
- [Troubleshooting](#troubleshooting)
- [Project Structure](#project-structure)
- [What I Learned](#what-i-learned)
- [Future Improvements](#future-improvements)

---

## Project Overview

The CloudOps Observability Platform is a practical DevOps/SRE project designed to observe the health and behavior of a containerized application and the Linux host running it.

The platform collects and presents three main types of operational data:

1. **Metrics** – Prometheus collects application and infrastructure metrics.
2. **Logs** – Promtail collects application logs and forwards them to Loki.
3. **Alerts and dashboards** – Grafana visualizes metrics and logs, while Prometheus evaluates alert rules and forwards firing alerts to Alertmanager.

The services are orchestrated using Docker Compose.

## Objectives

- Build a multi-container monitoring stack using Docker Compose.
- Monitor Flask application availability and performance.
- Collect Linux host metrics using Node Exporter.
- Store and query time-series metrics with Prometheus.
- Build Grafana dashboards for observability.
- Centralize application logs using Promtail and Loki.
- Configure Prometheus alert rules and Alertmanager integration.
- Validate alert configuration and test application failure/recovery behavior.
- Deploy and test the stack on AWS EC2 Ubuntu 24.04.

## Architecture

```mermaid
flowchart TB
    subgraph Application
        APP[Flask Application]
        APP -->|Application metrics| PROM
        APP -->|Application log files| PT
    end

    subgraph Monitoring
        NE[Node Exporter] -->|Host metrics| PROM
        PROM[Prometheus]
        PROM -->|PromQL queries| GRAF[Grafana]
        PROM -->|Firing alerts| AM[Alertmanager]
    end

    subgraph Logging
        PT[Promtail] -->|Push log streams| LOKI[Loki]
        LOKI -->|Log queries| GRAF
    end
```

### Data Flow

**Metrics Flow**

1. Flask exposes application metrics.
2. Node Exporter exposes host-level metrics.
3. Prometheus scrapes the configured targets.
4. Grafana queries Prometheus to display metrics.

**Logging Flow**

1. Flask generates application logs.
2. Promtail reads the configured log source.
3. Promtail forwards log streams to Loki.
4. Grafana queries Loki to explore logs.

**Alerting Flow**

1. Prometheus evaluates configured alert rules.
2. When an expression and duration condition are satisfied, Prometheus creates a firing alert.
3. Prometheus sends the alert to Alertmanager.
4. Alertmanager manages the alert according to its configuration.

---

## Technology Stack

| Technology | Usage |
|---|---|
| Linux / Ubuntu 24.04 | Host operating system |
| Docker | Container runtime |
| Docker Compose | Multi-container orchestration |
| Python | Application implementation |
| Flask | Application and HTTP endpoints |
| Prometheus 2.53.0 | Metrics collection and alert evaluation |
| Grafana 11.1.0 | Metrics and log visualization |
| Node Exporter | Linux host metrics |
| Loki | Log storage and querying |
| Promtail | Log collection and forwarding |
| Alertmanager | Alert management |
| YAML | Service and monitoring configuration |

## Services and Responsibilities

The Docker Compose stack contains seven services/containers.

| Service | Responsibility |
|---|---|
| Flask Application | Serves application endpoints and exposes application metrics |
| Prometheus | Scrapes targets, stores metrics, and evaluates alert rules |
| Grafana | Provides dashboards and visualization |
| Node Exporter | Exposes Linux host metrics |
| Loki | Receives and stores log streams |
| Promtail | Collects application logs and forwards them to Loki |
| Alertmanager | Receives and manages Prometheus alerts |

---

## Application Endpoints

The Flask application includes endpoints used for health checks and monitoring demonstrations.

| Endpoint | Purpose |
|---|---|
| `/health` | Returns application health status |
| `/slow` | Simulates a slow request for latency testing |
| `/error` | Generates an application error response for error-rate testing |

Example requests, assuming Flask is mapped to port 5000:

```bash
curl -i http://localhost:5000/health
curl -i http://localhost:5000/slow
curl -i http://localhost:5000/error
```

---

## Metrics and Monitoring

### Prometheus

Prometheus is configured to scrape the monitoring targets defined in the project configuration.

Monitored targets include:

- Flask application metrics.
- Node Exporter host metrics.

Useful Prometheus pages:

- Graph: `http://localhost:9090/graph`
- Targets: `http://localhost:9090/targets`
- Alerts: `http://localhost:9090/alerts`

### Node Exporter

Node Exporter exposes host-level Linux metrics that help monitor system resource usage and host health.

### Grafana

Grafana is connected to Prometheus for metrics and Loki for logs. A Grafana dashboard JSON file is included in the repository.

---

## Alerting

The project includes four Prometheus alert rules.

| Alert Rule | Purpose |
|---|---|
| `AppDown` | Detects when the Flask application target is unavailable |
| `NodeExporterDown` | Detects when the Node Exporter target is unavailable |
| `HighErrorRate` | Detects an elevated application error rate |
| `HighLatencyP95` | Detects elevated 95th-percentile request latency |

The exact expressions, thresholds, labels, annotations, and `for` durations are defined in the alert rules file.

### Alert Validation and Testing

- All four alert rules were successfully validated using `promtool`.
- **AppDown:** Observed firing during an application-down test.
- **Recovery:** After restarting Flask, `/health` returned a healthy response and the Prometheus Flask target returned to `UP`.
- **HighErrorRate:** Configured and syntax-validated; successful runtime firing is not yet confirmed.
- **HighLatencyP95:** Configured and syntax-validated; successful runtime firing is not yet confirmed.
- **NodeExporterDown:** Configured and syntax-validated; runtime firing is not yet confirmed.

A successful `promtool` validation confirms rule-file validity. It does not prove that an alert fired during runtime.

### Alertmanager

Alertmanager receives alerts from Prometheus and manages them according to its configured routing and receiver settings.

Do not commit real webhook URLs, credentials, or tokens to the repository.

---

## Logging

The logging pipeline uses Promtail and Loki.

1. Flask generates application logs.
2. Promtail reads the configured log source.
3. Promtail forwards log entries to Loki.
4. Grafana queries Loki to explore application logs.

This provides a centralized location to investigate application behavior alongside Prometheus metrics.

---

## Grafana Dashboard

A Grafana dashboard JSON file is included in the project repository.

The dashboard provides visualization for application and infrastructure metrics. Grafana can also be used to explore application logs stored in Loki.

To view the dashboard:

1. Start the Docker Compose stack.
2. Open Grafana.
3. Sign in using the configured credentials.
4. Confirm Prometheus and Loki are configured as data sources.
5. Open the provisioned or imported dashboard.

Never publish passwords or private credentials in the repository.

---

## Prerequisites

- Git
- Docker Engine
- Docker Compose plugin

Verify installations:

```bash
git --version
docker --version
docker compose version
```

---

## Run the Project Locally

### 1. Clone the repository

```bash
git clone https://github.com/Chandrashekhar-cloud/cloudops-observability-platform.git
cd cloudops-observability-platform
```

### 2. Review Configuration

Review the following configuration areas:

- Docker Compose service definitions.
- Prometheus scrape configuration.
- Prometheus alert rules.
- Grafana dashboard and provisioning configuration.
- Loki configuration.
- Promtail configuration.
- Alertmanager configuration.

Use the exact file paths in the repository. Keep secrets out of committed files.

### 3. Start the Stack

```bash
docker compose up -d --build
```

### 4. Check Container Status

```bash
docker compose ps
```

### 5. Inspect Logs

```bash
docker compose logs
```

Follow an individual service:

```bash
docker compose logs -f <service-name>
```

### 6. Stop the Stack

```bash
docker compose down
```

To remove named volumes as well, be aware that this deletes persisted data:

```bash
docker compose down -v
```

---

## Access the Services

The following are the default host ports. Confirm actual mappings in `docker-compose.yml`.

| Service | URL |
|---|---|
| Grafana | `http://localhost:3000` |
| Prometheus | `http://localhost:9090` |
| Flask Application | `http://localhost:5000` |
| Node Exporter | `http://localhost:9100/metrics` |
| Alertmanager | `http://localhost:9093` |

Loki and Promtail are primarily used through the Docker network and Grafana integration. Their host exposure depends on the Compose configuration.

---

## Validation and Testing

### 1. Verify Containers

```bash
docker compose ps
```

### 2. Verify Flask Health

```bash
curl -i http://localhost:5000/health
```

### 3. Verify Prometheus Targets

Open:

```text
http://localhost:9090/targets
```

Confirm that Flask and Node Exporter targets are being scraped successfully.

### 4. Validate Alert Rules

Run `promtool` against the alert rules file using its actual repository path.

For example:

```bash
promtool check rules alert_rules.yml
```

### 5. AppDown and Recovery Test

The AppDown scenario was tested by making the Flask application unavailable.

Observed behavior:

1. Flask became unavailable.
2. Prometheus detected that the Flask target was down.
3. The `AppDown` alert was observed firing.
4. Flask was restored.
5. The `/health` endpoint returned a healthy response.
6. The Flask target returned to `UP` in Prometheus.

### 6. Remaining Alert Tests

The `/error` and `/slow` endpoints can generate controlled application errors and slow requests.

The `HighErrorRate` and `HighLatencyP95` rules should only be described as runtime-tested after confirming that they enter the firing state in Prometheus and that the alerts are received by Alertmanager.

Test `NodeExporterDown` separately before claiming that it fired successfully.

---

## AWS EC2 Deployment

The platform was previously deployed and tested on an **AWS EC2 instance running Ubuntu 24.04**.

The deployment involved:

1. Launching an Ubuntu 24.04 EC2 instance.
2. Connecting through SSH.
3. Preparing the Linux environment and Docker tooling.
4. Getting the project onto the instance.
5. Starting services using Docker Compose.
6. Checking container status and monitoring interfaces.

### EC2 Security Considerations

- Allow SSH only from trusted source IP addresses.
- Restrict Grafana, Prometheus, and Alertmanager access to trusted networks.
- Do not expose administrative interfaces publicly without authentication.
- Never commit SSH keys, cloud credentials, passwords, or webhook secrets.

The historical deployment does not guarantee that the EC2 instance is still running or publicly reachable. Verify current availability before describing it as a live deployment.

---

## Troubleshooting

### Container Not Running

```bash
docker compose ps
docker compose logs <service-name>
```

### Prometheus Target is DOWN

1. Open the Prometheus targets page.
2. Check the target address and port.
3. Confirm the target container is running.
4. Check Docker network connectivity.
5. Inspect the target service logs.

### Grafana Dashboard Has No Data

1. Confirm Prometheus is running.
2. Confirm the target is `UP`.
3. Verify the Prometheus data source URL.
4. Check dashboard queries and time range.

### Logs Are Not Visible

1. Confirm Loki and Promtail are running.
2. Inspect Promtail logs for errors.
3. Verify log paths and volume mounts.
4. Confirm Loki is configured as a Grafana data source.

### Alert Does Not Fire

1. Open the Prometheus Alerts page.
2. Confirm the rule is loaded.
3. Check the expression and input metrics.
4. Review threshold and `for` duration.
5. Generate the required test condition.
6. Allow time for scraping and rule evaluation.
7. Check Alertmanager after Prometheus shows the alert as firing.

---

## Project Structure

The repository's actual folder and file names are authoritative. The main configuration areas include:

- Docker Compose service definitions.
- Flask application source.
- Prometheus scrape configuration.
- Prometheus alert rules.
- Grafana dashboard JSON and provisioning configuration.
- Loki configuration.
- Promtail configuration.
- Alertmanager configuration.

Refer to the repository tree for exact paths.

---

## What I Learned

- Containerizing and orchestrating multiple services using Docker Compose.
- Instrumenting and monitoring a Flask application.
- Collecting application and Linux host metrics using Prometheus and Node Exporter.
- Creating and validating Prometheus alert rules.
- Visualizing metrics and logs using Grafana.
- Building a centralized logging pipeline using Promtail and Loki.
- Integrating Prometheus with Alertmanager.
- Testing application availability and validating failure recovery.
- Deploying and operating a monitoring stack on AWS EC2 Ubuntu.
- Troubleshooting service health and monitoring pipelines.

---

## Future Improvements

- Complete runtime firing tests for `HighErrorRate` and `HighLatencyP95`.
- Perform and document a runtime `NodeExporterDown` test.
- Add authentication and secure access controls.
- Add automated integration tests for the observability stack.
- Improve dashboard coverage for application and infrastructure metrics.
- Document exact deployment commands and configuration paths.
- Add a repeatable deployment workflow.

---

## Author

**Chandrashekhar H S**

GitHub: [Chandrashekhar-cloud](https://github.com/Chandrashekhar-cloud)
