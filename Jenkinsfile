pipeline {
    agent any
    
    environment {
        PYTHON_VERSION = '3.9'
        ALLURE_RESULTS = 'reports/allure-results'
        ALLURE_REPORT = 'reports/allure-report'
        HTML_REPORT = 'reports/report.html'
    }
    
    stages {
        stage('Checkout') {
            steps {
                checkout scm
                script {
                    echo "Checked out code from ${env.BRANCH_NAME}"
                }
            }
        }
        
        stage('Setup Environment') {
            steps {
                script {
                    echo "Setting up Python environment"
                    sh '''
                        python3 -m venv venv
                        source venv/bin/activate
                        pip install --upgrade pip
                        pip install -r requirements.txt
                        playwright install
                    '''
                }
            }
        }
        
        stage('Environment Variables') {
            steps {
                script {
                    echo "Setting up environment variables"
                    withCredentials([
                        string(credentialsId: 'salesforce-username', variable: 'SALESFORCE_USERNAME'),
                        string(credentialsId: 'salesforce-password', variable: 'SALESFORCE_PASSWORD'),
                        string(credentialsId: 'salesforce-url', variable: 'SALESFORCE_URL'),
                        string(credentialsId: 'experience-site-url', variable: 'EXPERIENCE_SITE_URL'),
                        string(credentialsId: 'experience-site-username', variable: 'EXPERIENCE_SITE_USERNAME'),
                        string(credentialsId: 'experience-site-password', variable: 'EXPERIENCE_SITE_PASSWORD')
                    ]) {
                        sh '''
                            echo "SALESFORCE_USERNAME=${SALESFORCE_USERNAME}" > .env
                            echo "SALESFORCE_PASSWORD=${SALESFORCE_PASSWORD}" >> .env
                            echo "SALESFORCE_URL=${SALESFORCE_URL}" >> .env
                            echo "EXPERIENCE_SITE_URL=${EXPERIENCE_SITE_URL}" >> .env
                            echo "EXPERIENCE_SITE_USERNAME=${EXPERIENCE_SITE_USERNAME}" >> .env
                            echo "EXPERIENCE_SITE_PASSWORD=${EXPERIENCE_SITE_PASSWORD}" >> .env
                        '''
                    }
                }
            }
        }
        
        stage('Generate Test Data') {
            steps {
                script {
                    echo "Generating test data"
                    sh '''
                        source venv/bin/activate
                        python -c "from framework.test_data import test_data_manager; test_data_manager.generate_all_test_data()"
                    '''
                }
            }
        }
        
        stage('Lint Code') {
            steps {
                script {
                    echo "Running code linting"
                    sh '''
                        source venv/bin/activate
                        pip install flake8 black isort
                        flake8 framework/ tests/ --max-line-length=120 --ignore=E203,W503
                        black --check framework/ tests/
                        isort --check-only framework/ tests/
                    '''
                }
            }
        }
        
        stage('Run Smoke Tests') {
            steps {
                script {
                    echo "Running smoke tests"
                    sh '''
                        source venv/bin/activate
                        pytest -m smoke --alluredir=${ALLURE_RESULTS} --html=${HTML_REPORT} --self-contained-html -v
                    '''
                }
            }
            post {
                always {
                    publishHTML([
                        allowMissing: false,
                        alwaysLinkToLastBuild: true,
                        keepAll: true,
                        reportDir: 'reports',
                        reportFiles: 'report.html',
                        reportName: 'HTML Report'
                    ])
                }
            }
        }
        
        stage('Run Regression Tests') {
            steps {
                script {
                    echo "Running regression tests"
                    sh '''
                        source venv/bin/activate
                        pytest -m regression --alluredir=${ALLURE_RESULTS} --html=${HTML_REPORT} --self-contained-html -v
                    '''
                }
            }
            post {
                always {
                    publishHTML([
                        allowMissing: false,
                        alwaysLinkToLastBuild: true,
                        keepAll: true,
                        reportDir: 'reports',
                        reportFiles: 'report.html',
                        reportName: 'HTML Report'
                    ])
                }
            }
        }
        
        stage('Run All Tests') {
            when {
                anyOf {
                    branch 'main'
                    branch 'develop'
                }
            }
            steps {
                script {
                    echo "Running all tests"
                    sh '''
                        source venv/bin/activate
                        pytest --alluredir=${ALLURE_RESULTS} --html=${HTML_REPORT} --self-contained-html -v
                    '''
                }
            }
            post {
                always {
                    publishHTML([
                        allowMissing: false,
                        alwaysLinkToLastBuild: true,
                        keepAll: true,
                        reportDir: 'reports',
                        reportFiles: 'report.html',
                        reportName: 'HTML Report'
                    ])
                }
            }
        }
        
        stage('Generate Allure Report') {
            steps {
                script {
                    echo "Generating Allure report"
                    sh '''
                        source venv/bin/activate
                        allure generate ${ALLURE_RESULTS} -o ${ALLURE_REPORT} --clean
                    '''
                }
            }
        }
        
        stage('Archive Artifacts') {
            steps {
                script {
                    echo "Archiving test artifacts"
                    archiveArtifacts artifacts: 'reports/**/*', fingerprint: true
                    archiveArtifacts artifacts: 'logs/**/*', fingerprint: true
                    archiveArtifacts artifacts: 'screenshots/**/*', fingerprint: true
                }
            }
        }
    }
    
    post {
        always {
            script {
                echo "Pipeline execution completed"
                sh '''
                    source venv/bin/activate
                    echo "Test execution summary:"
                    echo "Allure results directory: ${ALLURE_RESULTS}"
                    echo "HTML report: ${HTML_REPORT}"
                    echo "Allure report: ${ALLURE_REPORT}"
                '''
            }
        }
        success {
            script {
                echo "Pipeline executed successfully"
                // Send success notification
            }
        }
        failure {
            script {
                echo "Pipeline failed"
                // Send failure notification
            }
        }
        unstable {
            script {
                echo "Pipeline is unstable"
                // Send unstable notification
            }
        }
    }
}
