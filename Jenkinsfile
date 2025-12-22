pipeline {
    agent any

    stages {
        stage('Checkout') {
                steps {
                    git branch: 'main',
                        url: 'https://github.com/rishwan-534/Bookswegan_project.git'
                }
            }
        

        stage('Install Dependencies') {
            steps {
                sh 'pip install -r requirements.txt'
            }
        }

        stage('Run Tests') {
            steps {
                // Run pytest and generate allure results
                sh 'pytest --alluredir=reports/allure-results'
            }
        }
    }

    post {
        always {
            // Generate Allure Report
            allure includeProperties: false, jdk: '', results: [[path: 'reports/allure-results']]
        }
    }
}
