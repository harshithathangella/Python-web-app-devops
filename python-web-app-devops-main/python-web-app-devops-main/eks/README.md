☸️ EKS Deployment Guide

This folder contains Kubernetes manifests required to deploy the Python Web App on Amazon EKS.

📂 Files Overview

File	Description
namespace.yaml-	Defines the Kubernetes namespace (python-web-app) for logical isolation.
configmap.yaml-	Stores non-sensitive environment variables for the app (e.g., APP_ENV, LOG_LEVEL).
deployment.yaml-	Specifies the app deployment, including container image, replicas, and resource limits.
ingress.yaml- Exposes the service externally through an Ingress controller (e.g., ALB or NGINX).

⚙️ Deployment Steps
# Step 1: Create Namespace
kubectl apply -f namespace.yaml

# Step 2: Apply ConfigMap
kubectl apply -f configmap.yaml -n python-web-app

# Step 3: Deploy Application
kubectl apply -f deployment.yaml -n python-web-app

# Step 4: Apply Ingress
kubectl apply -f ingress.yaml -n python-web-app

# Step 5: Verify
kubectl get all -n python-web-app

🔄 CI/CD Integration

This deployment is triggered automatically from GitHub Actions via:

Docker image build & push to DockerHub

Kubernetes deployment update through Helm or ArgoCD webhook

#Notes

Ensure your EKS cluster and Ingress Controller are configured before deployment.

Update image.repository and host values in manifests before applying.

ConfigMap values can be adjusted for environment-specific setups.