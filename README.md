# Kubernetes RCA Assistant

This repository contains a Kubernetes Root Cause Analysis (RCA) sidecar project designed to integrate with Prometheus, Alertmanager, and Coroot/ClickHouse for observability and automated incident insights.

## 📌 Features
- **Sidecar Service (slm.py)**: Collects and processes metrics/events for RCA.
- **Alertmanager Integration**: Configurations for routing alerts to Slack (via webhook placeholders).
- **ClickHouse Support**: Schema and statefulset manifests for telemetry storage.
- **Prometheus Connectivity**: Service monitors and rules for capturing anomalies.
- **Demo Recording**: A walkthrough video (`demo/rca-demo.mp4`) showing setup and RCA flow.

## 🗂 Repository Structure
kubernetes-rca-assistant/
├── Dockerfile
├── slm.py
├── slm-sidecar.yaml
├── alertmanager-config.yaml
├── alertmanager-secret.yaml   # placeholder only, no real secrets
├── alertmanager.yaml
├── clickhouse-service.yaml
├── clickhouse-statefulset.yaml
├── prometheus-cr.yaml
├── service-a/                 # sample microservice A
├── service-b/                 # sample microservice B
├── demo/
│   └── rca-demo.mp4
└── README.md

## 🚀 Getting Started

### Prerequisites
- Kubernetes cluster (v1.25+ recommended)
- Helm 3.x
- Prometheus Operator
- ClickHouse Operator

### Deployment Steps
1. **Deploy ClickHouse**
   ```bash
   kubectl apply -f clickhouse-service.yaml
   kubectl apply -f clickhouse-statefulset.yaml
   
2. **Deploy Prometheus CRDs and Service Monitors**
   '''bash
   kubectl apply -f prometheus-cr.yaml
   kubectl apply -f servicemonitors.yaml
   
3. **Configure Alertmanager**
Replace the placeholder webhook in alertmanager-secret.yaml with your actual Slack webhook (locally, not in GitHub):
yaml
slack_api_url: "<YOUR_SLACK_WEBHOOK_URL>"

Then apply:
bash
kubectl apply -f alertmanager-secret.yaml
kubectl apply -f alertmanager.yaml

4. **Deploy RCA Sidecar**
bash
kubectl apply -f slm-sidecar.yaml
