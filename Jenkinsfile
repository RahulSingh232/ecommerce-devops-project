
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
                echo 'Code downloaded successfully'
            }
        }

        stage('Test') {
            steps {
                echo 'Running application checks'
            }
        }
    }
}
