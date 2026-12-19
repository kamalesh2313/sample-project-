pipeline {
    agent any

    stages {

        stage('Checkout') {
            steps {
                checkout scm
            }
        }

        stage('Build Docker Image') {
            steps {
                sh 'docker build -t python-app:latest .'
            }
        }

        stage('Verify Image') {
            steps {
                sh 'docker image inspect python-app:latest'
            }
        }
    }
}
