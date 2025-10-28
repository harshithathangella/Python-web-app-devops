NGINX Ingress Controller Installation Guide

This document explains how to install and configure the NGINX Ingress Controller on your Amazon EKS cluster to enable external access for the Python Web App.

###Prerequisites

Before installing:

A running EKS cluster

kubectl configured with cluster access

Helm 3+ installed

Ingress enabled in your app manifests or Helm chart

Step 1: Add the NGINX Helm Repository
helm repo add ingress-nginx https://kubernetes.github.io/ingress-nginx
helm repo update

Step 2: Install NGINX Ingress Controller
helm install nginx-ingress ingress-nginx/ingress-nginx \
  --namespace ingress-nginx \
  --create-namespace \
  --set controller.replicaCount=2 \
  --set controller.service.type=LoadBalancer


This deploys the ingress controller and provisions an external LoadBalancer via AWS.

Step 3: Verify Installation
kubectl get pods -n ingress-nginx
kubectl get svc -n ingress-nginx


Once the EXTERNAL-IP of the nginx-ingress-controller service appears, your ingress is ready.

Step 4: Connect Your Application

Update your app’s Ingress resource (in eks/ingress.yaml or Helm chart):

annotations:
  kubernetes.io/ingress.class: nginx


Then apply:

kubectl apply -f eks/ingress.yaml

Step 5: Access the App

Once DNS or IP is available, access your app:

http://<EXTERNAL-IP>/

🧹 Optional: Uninstall
helm uninstall nginx-ingress -n ingress-nginx
kubectl delete namespace ingress-nginx