# CloudOps Observability Platform

![Docker](https://img.shields.io/badge/Docker-Containerized-2496ED?logo=docker&logoColor=white)
![Prometheus](https://img.shields.io/badge/Prometheus-Monitoring-E6522C?logo=prometheus&logoColor=white)
![Grafana](https://img.shields.io/badge/Grafana-Dashboards-F46800?logo=grafana&logoColor=white)
![Loki](https://img.shields.io/badge/Loki-Logging-0A0A0A)
![Alertmanager](https://img.shields.io/badge/Alertmanager-Alerts-E6522C)
![Status](https://img.shields.io/badge/Status-Complete-success)

A Docker-based observability platform that monitors Flask application health, tracks Service Level Objectives (SLOs), collects infrastructure metrics and logs, and detects application failures using Prometheus, Grafana, Loki, and Alertmanager.

---

## Problem Statement

Applications need continuous monitoring to identify availability issues, high error rates, and slow response times before they significantly affect users. This project implements a centralized observability solution to monitor application and infrastructure health.

---

## Architecture

```mermaid
flowchart TD
    A[Flask Application] -->|Application Metrics| B[Prometheus]
    C[Node Exporter] -->|System Metrics| B
    B -->|Evaluate Alert Rules| D[Alertmanager]

    A -->|Application Logs| E[Promtail]
    E --> F[Loki]
    F --> G[Grafana]

    B -->|Metrics| G
    D -->|Alert Management| H[Configured Receiver]
