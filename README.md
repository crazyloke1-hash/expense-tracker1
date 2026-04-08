# Expense Tracker - Multi-Version DevOps Project

A progressive expense tracker application with three versions, deployed across Docker, Kubernetes, and CI/CD pipeline.

## 📋 Project Structure

```
expense-tracker/
├── app.py                    # v2: File storage version
├── v3_app.py               # v3: Enhanced version with delete & load
├── Dockerfile              # Generic Dockerfile (v2)
├── Dockerfile.v1           # v1: Basic version
├── Dockerfile.v2           # v2: File storage version
├── Dockerfile.v3           # v3: Enhanced version
├── Jenkinsfile             # CI/CD Pipeline
├── docker-compose.yml      # Local testing
├── requirements.txt        # Python dependencies
├── k8s/                    # Kubernetes manifests
│   ├── namespace.yaml
│   ├── deployment-v1.yaml
│   ├── deployment-v2.yaml
│   ├── deployment-v3.yaml
│   ├── service-v1.yaml
│   ├── service-v2.yaml
│   └── service-v3.yaml
└── README.md
```

## 🚀 Version Features

### v1: Basic Expense Tracker
- Add expenses
- View expenses
- Calculate total
- Exit

### v2: File Storage
- All v1 features
- **Persistent file storage** (data.txt)
- Expenses saved to file

### v3: Enhanced Version
- All v2 features
- **Load expenses on startup**
- **Delete expenses**
- Formatted currency display
- Better error handling

## 🏃 Quick Start

### Option 1: Local Python
```bash
# v2
python app.py

# v3
python v3_app.py
```

### Option 2: Docker
```bash
# Build all versions
docker build -f Dockerfile.v1 -t expense-tracker:v1 .
docker build -f Dockerfile.v2 -t expense-tracker:v2 .
docker build -f Dockerfile.v3 -t expense-tracker:v3 .

# Run individually
docker run -it expense-tracker:v1
docker run -it -v $(pwd)/data-v2:/app/data expense-tracker:v2
docker run -it -v $(pwd)/data-v3:/app/data expense-tracker:v3
```

### Option 3: Docker Compose
```bash
docker-compose up -d

# Access via:
# v1: localhost:8001
# v2: localhost:8002
# v3: localhost:8003
```

## ☸️ Kubernetes Deployment

### Prerequisites
- Kubernetes cluster running (Minikube, Docker Desktop K8s, etc.)
- kubectl configured

### Deploy
```bash
# Create namespace
kubectl apply -f k8s/namespace.yaml

# Deploy all versions
kubectl apply -f k8s/deployment-v1.yaml
kubectl apply -f k8s/deployment-v2.yaml
kubectl apply -f k8s/deployment-v3.yaml

# Create services
kubectl apply -f k8s/service-v1.yaml
kubectl apply -f k8s/service-v2.yaml
kubectl apply -f k8s/service-v3.yaml

# Or apply all at once
kubectl apply -f k8s/
```

### Access Services
```bash
# Get NodePorts
kubectl get svc -n expense-tracker

# For Minikube:
minikube service expense-tracker-v1-service -n expense-tracker
minikube service expense-tracker-v2-service -n expense-tracker
minikube service expense-tracker-v3-service -n expense-tracker

# Or directly:
# v1: localhost:30001
# v2: localhost:30002
# v3: localhost:30003
```

### Monitor Deployments
```bash
# Check pod status
kubectl get pods -n expense-tracker

# View logs
kubectl logs -n expense-tracker -l app=expense-tracker

# Describe deployment
kubectl describe deployment expense-tracker-v1 -n expense-tracker
```

## 🔄 Jenkins CI/CD Pipeline

### Setup
1. Create Jenkins credentials for:
   - Docker Registry (docker-username, docker-password)
   - Kubernetes config (kubeconfig)

2. Create Pipeline job with Jenkinsfile from this repo

### Pipeline Stages
1. **Checkout** - Clone repository
2. **Build Docker Images** - Build v1, v2, v3 in parallel
3. **Push to DockerHub** - Push images with tags
4. **Deploy to Kubernetes** - Apply K8s manifests
5. **Verify Deployment** - Check pods and services

### Run Pipeline
```
Trigger build → Images built → Pushed to DockerHub → Deployed to K8s
```

## 🐳 Docker Hub

Images are pushed to:
- `crazyloke1-hash/expense-tracker:v1`
- `crazyloke1-hash/expense-tracker:v2`
- `crazyloke1-hash/expense-tracker:v3`

## 📊 Git Branches

```
master   → Main branch with all versions
v1       → v1 version
v2       → v2 version with file storage
v3       → v3 enhanced version
```

## 🔧 Push Commands

```bash
# Push all versions
git push origin master
git push origin v1
git push origin v2
git push origin v3
```

## 📝 File Formats

### data.txt (v2/v3)
```
Salary,50000
Groceries,200.50
Gas,45.75
```

## 🛠️ Troubleshooting

### Docker Build Issues
```bash
# Check Docker daemon
docker info

# Build with verbose output
docker build -f Dockerfile.v2 -t expense-tracker:v2 . --progress=plain
```

### Kubernetes Issues
```bash
# Check cluster status
kubectl cluster-info
kubectl get nodes

# Check namespace
kubectl get namespace expense-tracker

# View pod logs
kubectl logs pod-name -n expense-tracker
```

### Jenkins Issues
- Check credentials in Jenkins
- Verify Docker and kubectl are installed on Jenkins agent
- Check kubeconfig permissions

## 📚 Additional Resources

- [Docker Documentation](https://docs.docker.com/)
- [Kubernetes Documentation](https://kubernetes.io/docs/)
- [Jenkins Documentation](https://www.jenkins.io/doc/)

## 👨‍💻 Author

crazyloke1-hash (GitHub)

---

**Made for DevOps learning and practice** 🎓
