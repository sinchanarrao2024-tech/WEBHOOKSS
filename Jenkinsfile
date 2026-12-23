
pipeline {
    agent any

    stages {

        stage('Checkout') {
            steps {
                echo 'Checking out source code from GitHub'
                checkout scm
            }
        }

        stage('Build') {
            steps {
                echo 'Checking Python application'

                bat '''
                "C:\\Users\\STUDENT\\AppData\\Local\\Python\\bin\\python.exe" -m py_compile app.py
                '''
            }
        }

        stage('Test') {
            steps {
                echo 'Executing automated tests'

                bat '''
                "C:\\Users\\STUDENT\\AppData\\Local\\Python\\bin\\python.exe" -m unittest app
                '''
            }
        }

        stage('Run Application') {
            steps {
                echo 'Running Python application'

                bat '''
                "C:\\Users\\STUDENT\\AppData\\Local\\Python\\bin\\python.exe" app.py
                '''
            }
        }
    }

    post {
        success {
            echo '======='
            echo 'CI PIPELINE COMPLETED SUCCESSFULLY!'
            echo '========'
        }

        failure {
            echo '========='
            echo 'CI PIPELINE FAILED!'
            echo 'Please check the Console Output.'
            echo '=========='
        }

        always {
            echo 'Jenkins Pipeline Execution Completed'
        }
    }
}
