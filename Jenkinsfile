
pipeline {
    agent any

    stages {
        stage('Checkout') {
            steps {
                echo 'Starting E-commerce CI/CD Pipeline'

                git branch: 'main',
                    url: 'https://github.com/RahulSingh232/ecommerce-devops-project.git'
            }
        }

        stage('Build') {
            steps {
                echo 'Installing Python dependencies'

                sh 'python3 --version'
                sh 'python3 -m venv venv'
                sh 'venv/bin/python -m pip install -r requirements.txt'
            }
        }

        stage('Test') {
            steps {
                echo 'Running application tests'

                sh 'venv/bin/python -m pytest -v'
            }
        }

        stage('Docker Build') {
            steps {
                echo 'Building E-commerce Docker Image'

                sh 'docker build -t ecommerce-app:latest .'
            }
        }

        stage('Deploy') {
            steps {
                echo 'Deploying E-commerce Application'

                sh 'docker rm -f ecommerce-cd || true'
                sh 'docker run -d --name ecommerce-cd -p 5000:5000 ecommerce-app:latest'
            }
        }
    }
}

