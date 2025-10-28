# Python Web App with DevOps Deployment

A lightweight Python Flask web application deployed using a complete DevOps workflow.  
This project demonstrates modern containerized deployment using Docker, Kubernetes (EKS), Helm, and GitOps with ArgoCD.

---

## 🚀 Features
- Python Flask backend serving static and dynamic web pages
- Dockerized for consistent environment setup
- CI/CD automation via GitHub Actions
- Kubernetes deployment using Helm charts
- GitOps-based continuous delivery using ArgoCD
- Ingress routing with NGINX controller
- Scalable and production-ready setup on AWS EKS

---

## 🛠️ Tech Stack
**Application:** Python, Flask, Gunicorn  
**Containerization:** Docker  
**Orchestration:** Kubernetes (EKS)  
**CI/CD:** GitHub Actions  
**Configuration Management:** Helm  
**Continuous Delivery:** ArgoCD  
**Ingress & Load Balancing:** NGINX  

---

## 📂 Project Structure
python-web-app-devops/
│
├── app.py # Flask web application
├── requirements.txt # Python dependencies
├── Dockerfile # Container configuration
├── helm/ # Helm charts for Kubernetes deployment
├── k8s/ # Kubernetes manifests
├── gitops/ # ArgoCD GitOps configuration
├── static/ # HTML static pages
└── .github/workflows/

# CI/CD pipeline configuration
## ⚙️ How to Run Locally

### 1. Clone the repository
```bash
git clone https://github.com/<your-username>/python-web-app-devops.git
cd python-web-app-devops

### 2. Install dependencies
pip install -r requirements.txt

### 3. Run the app
python app.py


Visit: http://localhost:8080