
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
                bat 'python --version'
                bat 'python -m venv venv'
                bat 'venv\\Scripts\\python -m pip install -r requirements.txt'
            }
        }

        stage('Test') {
            steps {
                echo 'Running application tests'
                bat 'venv\\Scripts\\python -m pytest -v'
            }
        }
    }
}

