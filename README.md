# Three Service Kubernetes Project

![Kubernetes](https://img.shields.io/badge/Kubernetes-326CE5?style=flat-square&logo=kubernetes&logoColor=white)
![Docker](https://img.shields.io/badge/Docker-2496ED?style=flat-square&logo=docker&logoColor=white)
![NGINX](https://img.shields.io/badge/NGINX_Ingress-009639?style=flat-square&logo=nginx&logoColor=white)
![Flask](https://img.shields.io/badge/Flask-000000?style=flat-square&logo=flask&logoColor=white)
![CI](https://github.com/kunwaradityasingh-boy/three-service-k8s-project/actions/workflows/ci.yml/badge.svg)
![License](https://img.shields.io/badge/License-MIT-35D6F2?style=flat-square)

A Kubernetes project demonstrating three independent services using Docker, Kubernetes Deployments, Services, Namespace, and NGINX Ingress Controller.

## Architecture

The project contains three services:

- `/` → Nginx Service
- `/notes` → Notes Service
- `/third` → Third Flask Service

Each application runs with 2 replicas for high availability.

## Project Architecture

```text
User
  |
  v
NGINX Ingress Controller
  |
  +---- / ------> Nginx Service ------> Nginx Deployment ------> 2 Pods
  |
  +---- /notes -> Notes Service ------> Notes Deployment ------> 2 Pods
  |
  +---- /third -> Third Service ------> Third Deployment ------> 2 Pods
```

## Services

### 1. Nginx Service

- Technology: Nginx
- Port: 80
- Replicas: 2
- Route: `/`

### 2. Notes Service

- Technology: Python Flask
- Port: 8000
- Replicas: 2
- Route: `/notes`

### 3. Third Service

- Technology: Python Flask
- Port: 5000
- Replicas: 2
- Route: `/third`

## Kubernetes Namespace

All application resources are deployed inside the following namespace:

```bash
three-services
```

## Project Structure

```text
three-service-k8s-project/
├── nginx/
│   ├── index.html
│   ├── Dockerfile
│   ├── deployment.yml
│   └── service.yml
│
├── notes/
│   ├── app.py
│   ├── requirements.txt
│   ├── Dockerfile
│   ├── deployment.yml
│   └── service.yml
│
├── third-services/
│   ├── app.py
│   ├── requirements.txt
│   ├── Dockerfile
│   ├── deployment.yml
│   └── service.yml
│
├── ingress.yml
└── README.md
```

## Kubernetes Resources

- 1 Namespace
- 3 Deployments
- 3 Services
- 6 Application Pods
- NGINX Ingress Controller
- 1 Ingress Resource

## Verify Kubernetes Resources

```bash
kubectl get all -n three-services
```

Check Ingress:

```bash
kubectl get ingress -n three-services
```

Check Ingress Controller:

```bash
kubectl get pods -n ingress-nginx
```

## Access the Application

Port-forward the NGINX Ingress Controller:

```bash
kubectl port-forward -n ingress-nginx service/ingress-nginx-controller 8080:80
```

Open in browser:

```text
http://localhost:8080/
http://localhost:8080/notes
http://localhost:8080/third
```

## Concepts Used

- Docker
- Kubernetes
- Pods
- Deployments
- Services
- Namespace
- Replicas
- NGINX Ingress Controller
- Path-Based Routing
- Container Networking
- High Availability

## Author

Kunwar Aditya Singh

Cloud & DevOps Project
