# CI/CD Performance Optimization Platform

## Overview

This project demonstrates a cloud-native CI/CD optimization platform built using GitHub Actions, Docker, Kubernetes, Terraform, AWS, Prometheus, and Grafana.

The project simulates a scalable DevOps workflow focused on automated builds, containerized deployment, infrastructure provisioning, monitoring, and CI/CD performance benchmarking.

## Key Features

- Automated CI/CD pipeline using GitHub Actions
- Python FastAPI application with health check endpoints
- Docker-based containerization
- Kubernetes deployment and service configuration
- Terraform-based AWS infrastructure provisioning
- Benchmark script to simulate CI/CD workload execution
- Prometheus and Grafana monitoring configuration

## Tech Stack

- Python
- FastAPI
- GitHub Actions
- Docker
- Kubernetes
- Terraform
- AWS
- Prometheus
- Grafana
- Bash

## Project Structure

```bash
ci-cd-performance-optimization-platform/
│
├── app/
│   ├── main.py
│   └── requirements.txt
│
├── docker/
│   └── Dockerfile
│
├── kubernetes/
│   ├── deployment.yaml
│   └── service.yaml
│
├── terraform/
│   ├── main.tf
│   ├── variables.tf
│   └── outputs.tf
│
├── .github/
│   └── workflows/
│       └── ci-cd-pipeline.yml
│
├── monitoring/
│   ├── prometheus.yml
│   └── grafana-dashboard.json
│
├── scripts/
│   └── benchmark.sh
│
└── README.md
```

## Run Locally

```bash
cd app
pip install -r requirements.txt
uvicorn main:app --reload
```

Open:

```bash
http://127.0.0.1:8000
```

Health check:

```bash
http://127.0.0.1:8000/health
```

## Build Docker Image

```bash
docker build -t ci-cd-performance-platform -f docker/Dockerfile .
```

## Run Docker Container

```bash
docker run -p 8000:8000 ci-cd-performance-platform
```

## Deploy to Kubernetes

```bash
kubectl apply -f kubernetes/deployment.yaml
kubectl apply -f kubernetes/service.yaml
```

## Run Benchmark Script

```bash
chmod +x scripts/benchmark.sh
./scripts/benchmark.sh
```

## Terraform Usage

Go to the Terraform folder:

```bash
cd terraform
terraform init
terraform plan
terraform apply
```

> Note: Update the AMI ID in `variables.tf` based on your AWS region before applying.

## Resume Project Description

**CI/CD Performance Optimization Platform**

- Built a cloud-native CI/CD optimization platform using GitHub Actions, Docker, Kubernetes, and AWS to simulate scalable build and deployment workflows.
- Developed automated benchmarking pipelines to analyze CI execution times, infrastructure utilization, and deployment bottlenecks across distributed workloads.
- Implemented ephemeral container-based execution environments improving build isolation, scalability, and resource efficiency.
- Designed observability dashboards using Prometheus and Grafana to monitor pipeline health, execution latency, and system reliability in real time.

## Skills Demonstrated

- CI/CD automation
- GitHub Actions
- Docker containerization
- Kubernetes orchestration
- Terraform infrastructure automation
- AWS cloud infrastructure
- Monitoring and observability
- Pipeline benchmarking
- DevOps troubleshooting
- Cloud-native engineering
