# 🚀 Python (Flask) CI/CD Deployment on Kubernetes

## 📌 Project Overview
This project demonstrates a **CI/CD pipeline** for deploying **SchoolDesk**, a Python (Flask) School Management System, on **Kubernetes**.

The solution integrates **GitHub, Jenkins, Docker and Docker Hub** to build and deploy the application, with **MongoDB Atlas** as the database.

It ensures:
- Consistent builds
- Fewer manual deployment steps
- Containerized infrastructure

---

## 🏫 Application Features
- Students, teachers, classes, attendance, exams and results
- Fees, homework, timetable, notices, library and transport
- Role-based access for Admin, Teacher, Staff, Parent and Student

---

🏗️ Architecture Overview
🔄 Deployment Flow
Developer → GitHub → Jenkins (EC2) → Docker Build → Amazon ECR → AWS EKS → Load Balancer → Internet Users

## 🛠️ Technology Stack

| Category | Tools & Services |
|---|---|
| Backend | Python, Flask |
| Database | MongoDB Atlas |
| Source Control | Git, GitHub |
| CI/CD Tool | Jenkins |
| Containerization | Docker |
| Container Registry | Docker Hub |
| Orchestration | Kubernetes |

---

## 🔄 CI/CD Pipeline Workflow
1. Developer pushes code to GitHub
2. The Jenkins build is started
3. Jenkins checks out the code
4. Docker builds the image and installs dependencies
5. The image is pushed to Docker Hub
6. Kubernetes deploys the new version
7. Users access the application through NodePort

---

## ⚙️ Pipeline Stages

### 🔹 Continuous Integration (CI)
- Source code checkout
- Docker image creation
- Push image to Docker Hub

### 🔹 Continuous Delivery (CD)
- Deploy the updated image to Kubernetes
- Restart the application (brief downtime)
- Show the service details

---

## 📁 Project Structure
```
SchoolManagementSystem/
├── app.py
├── mongo_store.py
├── requirements.txt
├── Dockerfile
├── Jenkinsfile
├── k8s/
│   ├── deployment.yaml
│   └── service.yaml
└── README.md
```

---

## 📋 Prerequisites
- Jenkins with Docker and kubectl access
- A Kubernetes cluster
- Docker Hub credentials in Jenkins with ID `docker`
- MongoDB Atlas, with your IP allowed under Network Access
- A `.env` file, added as a secret:
```bash
kubectl create secret generic app-env --from-file=.env
```

---

## 💻 Local Development
```bash
pip install -r requirements.txt
python app.py
```
Open `http://127.0.0.1:5000`

## 🐳 Build & Run Docker Image
```bash
docker build -t school-app .
docker run -p 5000:5000 -v "${PWD}/.env:/app/.env:ro" school-app
```

## ☸️ Deploy to Kubernetes
```bash
kubectl apply -f k8s/
```
Open `http://localhost:30007` (Docker Desktop)

---

## 🔗 Connect With Me
LinkedIn: https://www.linkedin.com/in/dilshadashraf7/

## 📌 Author
**Dilshad Ashraf**
DevOps & Cloud Enthusiast 🚀
