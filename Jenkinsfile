
pipeline {
    agent any

    stages {

        stage('Checkout') {
            steps {
                echo 'Checking out source code'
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
                "C:\\Users\\STUDENT\\AppData\\Local\\Python\\bin\\python.exe" -m unittest discover -s . -p "test_*.py" -v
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
            echo 'CI PIPELINE COMPLETED SUCCESSFULLY!'
        }

        failure {
            echo 'CI PIPELINE FAILED!'
            echo 'Check Console Output for errors.'
        }

        always {
            echo 'Jenkins Pipeline Execution Completed'
        }
    }
}
