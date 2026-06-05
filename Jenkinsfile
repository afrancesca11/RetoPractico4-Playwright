pipeline {
    agent any

    environment {
        PYTHON_VENV = "/Users/dekoding/Documents/Curso Lite Thinking/Reto Practico 4/Playwright-Trabajo final/.venv"
        JAVA_HOME   = "/opt/homebrew/opt/openjdk@21"
        PATH        = "${PYTHON_VENV}/bin:/opt/homebrew/bin:${JAVA_HOME}/bin:${env.PATH}"
        PROJECT_DIR = "/Users/dekoding/Documents/Curso Lite Thinking/Reto Practico 4/Playwright-Trabajo final"
    }

    stages {

        stage('Verify Tools') {
            steps {
                sh 'python3 --version'
                sh 'pytest --version'
                sh 'java -version'
            }
        }

        stage('Install Dependencies') {
            steps {
                dir("${PROJECT_DIR}") {
                    sh 'pip install --quiet -r requirements.txt'
                    sh 'playwright install chromium'
                }
            }
        }

        stage('Run Tests') {
            steps {
                dir("${PROJECT_DIR}") {
                    catchError(buildResult: 'FAILURE', stageResult: 'FAILURE') {
                        sh 'pytest'
                    }
                }
            }
        }

        stage('Collect Results') {
            steps {
                sh 'rm -rf "${WORKSPACE}/allure-results"'
                sh 'cp -r "${PROJECT_DIR}/allure-results" "${WORKSPACE}/allure-results"'
            }
        }

        stage('Publish Allure Report') {
            steps {
                allure([
                    reportBuildPolicy: 'ALWAYS',
                    results: [[path: 'allure-results']]
                ])
            }
        }
    }

    post {
        always {
            echo "Pipeline finished — status: ${currentBuild.currentResult}"
        }
        success {
            echo "All tests passed."
        }
        failure {
            echo "One or more tests failed. Check the Allure report for details."
        }
    }
}
