
# DevOps Setup Guide – Python Web App

This document outlines the complete DevOps pipeline used to deploy the Python Flask application using AWS EKS, Helm, and ArgoCD.

---

## 🏗️ 1. Dockerization
**Dockerfile**
- Multi-layer image using `python:3.11-slim`
- Installs dependencies from `requirements.txt`
- Runs the app via Gunicorn for production performance

Build & push image:
```bash
docker build -t <your-dockerhub-username>/python-web-app:latest .
docker push <your-dockerhub-username>/python-web-app:latest

2. CI/CD Pipeline (GitHub Actions)

Path: .github/workflows/cicd.yaml

Stages:

Build & Test: Installs dependencies and runs unit tests.

Docker Build: Creates Docker image for the app.

Push to Registry: Publishes image to Docker Hub or ECR.

Helm Deploy (optional): Deploys to Kubernetes cluster.

Trigger: on push to main.

3. Kubernetes Deployment

Manifests: located under k8s/manifests/

Includes:

deployment.yaml – defines app pods

service.yaml – exposes app internally

ingress.yaml – routes traffic through NGINX

Deploy manually:

kubectl apply -f k8s/manifests/

4. Helm Chart

Path: helm/python-web-app-chart/

Customizable values in values.yaml:

replicaCount: 2
image:
  repository: <your-dockerhub-username>/python-web-app
  tag: latest
service:
  type: ClusterIP
  port: 8080


Deploy using Helm:

helm install python-web-app ./helm/python-web-app-chart

5. GitOps with ArgoCD

Path: gitops/argocd/

ArgoCD continuously watches the repository and synchronizes deployments whenever Helm values or manifests change.

Steps:

Install ArgoCD in EKS

Connect this repo as a Git source

Define Application manifest

ArgoCD automatically applies updates

6. AWS EKS Setup

Scripts under eks/ guide you through:

Creating an EKS cluster (optionally with Fargate)

Installing kubectl, awscli, eksctl

Configuring IAM roles and permissions

Deploy app:

kubectl get svc
kubectl get pods

7. Observability & Scaling

Horizontal Pod Autoscaler for CPU-based scaling

Logging via CloudWatch

Optional Prometheus integration

8. Security Practices

Use non-root Docker user

Scan image vulnerabilities (Trivy/GitHub Dependabot)

Secrets stored in Kubernetes Secrets or AWS Secrets Manager

Summary

This project demonstrates a full DevOps lifecycle for a Python-based web app — from code to Kubernetes — integrating CI/CD, GitOps, and cloud-native deployment best practices.