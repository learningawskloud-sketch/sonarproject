pipeline {
    agent any

    stages {
        stage('Checkout and Validate') {
            steps {
                checkout scm
                script {
                    if (!fileExists('sample.py')) {
                        error('sample.py was not found in the Jenkins workspace. Add it to the repository being checked out.')
                    }
                }
            }
        }

        stage('SonarQube Analysis') {
            steps {
                script {
                    def scannerHome = tool 'SonarScanner'

                    withSonarQubeEnv('SonarQube') {
                        bat """
                            "${scannerHome}\\bin\\sonar-scanner.bat" ^
                            -Dsonar.projectKey=test ^
                            -Dsonar.projectName=test ^
                            -Dsonar.sources=. ^
                            -Dsonar.inclusions=sample.py ^
                            -Dsonar.sourceEncoding=UTF-8
                        """
                    }
                }
            }
        }
    }

    post {
        success {
            echo 'SonarQube scan submitted successfully!'
        }
        failure {
            echo 'SonarQube scan failed!'
        }
    }
}
