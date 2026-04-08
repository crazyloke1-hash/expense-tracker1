pipeline {
    agent any

    environment {
        DOCKER_REGISTRY = 'docker.io'
        DOCKER_USERNAME = credentials('docker-username')
        DOCKER_PASSWORD = credentials('docker-password')
        GIT_REPO = 'https://github.com/crazyloke1-hash/expense-tracker.git'
        KUBECONFIG = credentials('kubeconfig')
    }

    stages {
        stage('Checkout') {
            steps {
                echo '📥 Checking out code...'
                git branch: 'master', url: "${GIT_REPO}"
            }
        }

        stage('Build Docker Images') {
            parallel {
                stage('Build v1') {
                    steps {
                        echo '🔨 Building v1 image...'
                        sh 'docker build -f Dockerfile.v1 -t ${DOCKER_USERNAME}/expense-tracker:v1 .'
                    }
                }
                stage('Build v2') {
                    steps {
                        echo '🔨 Building v2 image...'
                        sh 'docker build -f Dockerfile.v2 -t ${DOCKER_USERNAME}/expense-tracker:v2 .'
                    }
                }
                stage('Build v3') {
                    steps {
                        echo '🔨 Building v3 image...'
                        sh 'docker build -f Dockerfile.v3 -t ${DOCKER_USERNAME}/expense-tracker:v3 .'
                    }
                }
            }
        }

        stage('Push to DockerHub') {
            steps {
                echo '🚀 Pushing images to DockerHub...'
                sh '''
                    echo $DOCKER_PASSWORD | docker login -u $DOCKER_USERNAME --password-stdin
                    docker push ${DOCKER_USERNAME}/expense-tracker:v1
                    docker push ${DOCKER_USERNAME}/expense-tracker:v2
                    docker push ${DOCKER_USERNAME}/expense-tracker:v3
                    docker logout
                '''
            }
        }

        stage('Deploy to Kubernetes') {
            steps {
                echo '☸️ Deploying to Kubernetes...'
                sh '''
                    kubectl apply -f k8s/namespace.yaml
                    kubectl apply -f k8s/deployment-v1.yaml
                    kubectl apply -f k8s/deployment-v2.yaml
                    kubectl apply -f k8s/deployment-v3.yaml
                    kubectl apply -f k8s/service-v1.yaml
                    kubectl apply -f k8s/service-v2.yaml
                    kubectl apply -f k8s/service-v3.yaml
                '''
            }
        }

        stage('Verify Deployment') {
            steps {
                echo '✅ Verifying deployment...'
                sh '''
                    kubectl get pods -n expense-tracker
                    kubectl get svc -n expense-tracker
                '''
            }
        }
    }

    post {
        success {
            echo '✨ Pipeline completed successfully!'
        }
        failure {
            echo '❌ Pipeline failed!'
        }
    }
}
