pipeline {
    agent any

    options {
        skipDefaultCheckout(true)
    }

    triggers {
        cron('TZ=Asia/Kolkata\n0 9 * * *')
    }

    stages {
        stage('Clean checkout') {
            steps {
                deleteDir()
                checkout scm
            }
        }

        stage('Install dependencies') {
            steps {
                bat 'python -m pip install -r requirements.txt'
                bat 'python -m playwright install chromium'
            }
        }

        stage('Register fresh user') {
            steps {
                bat 'python scripts\\register_user.py'
            }
        }

        stage('Run login tests') {
            environment {
                CI = 'true'
            }
            steps {
                bat 'python -m pytest -q'
            }
        }
    }

    post {
        always {
            archiveArtifacts artifacts: 'report.html', allowEmptyArchive: true
            bat 'if exist .parabank_credentials.json del /f /q .parabank_credentials.json'
        }
    }
}
