pipeline {
    agent any

    environment {
        DOTNET_CLI_TELEMETRY_OPTOUT = '1'
        DOTNET_NOLOGO = '1'
        DOTNET_ROOT = '/usr/share/dotnet'
    }

    options {
        timestamps()
        disableConcurrentBuilds()
        buildDiscarder(logRotator(numToKeepStr: '10'))
    }

    stages {
        stage('Checkout') {
            steps {
                checkout scm
            }
        }

        stage('Restore') {
            steps {
                sh 'dotnet restore Aspirra.slnx'
            }
        }

        stage('Build') {
            steps {
                sh 'dotnet build Aspirra.slnx --no-restore --configuration Release'
            }
        }

        stage('Test') {
            steps {
                sh '''
                    rm -rf "${WORKSPACE}/artifacts/coverage" "${WORKSPACE}/artifacts/junit"
                    dotnet test Aspirra.slnx --no-build --configuration Release \\
                        --settings coverlet.runsettings \\
                        --collect:"XPlat Code Coverage" \\
                        --results-directory "${WORKSPACE}/artifacts/coverage" \\
                        --logger "console;verbosity=minimal" \\
                        --logger "junit;LogFilePath=${WORKSPACE}/artifacts/junit/{assembly}-{framework}.xml"
                '''
            }
            post {
                always {
                    junit allowEmptyResults: true, testResults: 'artifacts/junit/**/*.xml'
                }
            }
        }

        stage('SonarQube') {
            steps {
                script {
                    def hasToken = false
                    try {
                        withCredentials([string(credentialsId: 'sonar-token', variable: 'SONAR_TOKEN')]) {
                            hasToken = true
                            sh '''
                                dotnet sonarscanner begin \\
                                    /k:"AIU-SoftWave_Aspirra" \\
                                    /o:"aboosalh" \\
                                    /d:sonar.host.url="https://sonarcloud.io" \\
                                    /d:sonar.token="$SONAR_TOKEN" \\
                                    /d:sonar.qualitygate.wait=true \\
                                    /d:sonar.cs.opencover.reportsPaths="${WORKSPACE}/artifacts/coverage/**/coverage.opencover.xml"
                                dotnet build Aspirra.slnx --no-restore --configuration Release
                                dotnet sonarscanner end /d:sonar.token="$SONAR_TOKEN"
                            '''
                        }
                    } catch (e) {
                        hasToken = false
                        echo "Skipping SonarQube: the 'sonar-token' credential is not configured (${e.message})."
                    }

                    if (!hasToken) {
                        echo 'Skipping SonarQube analysis because no token is configured.'
                    }
                }
            }
        }

        stage('Archive') {
            steps {
                archiveArtifacts allowEmptyArchive: true, artifacts: 'artifacts/coverage/**, artifacts/junit/**'
            }
        }

        stage('Manual Approval') {
            agent none
            when {
                expression {
                    return !env.CHANGE_ID && (!env.BRANCH_NAME || env.BRANCH_NAME == 'main' || env.BRANCH_NAME == 'develop')
                }
            }
            options {
                timeout(time: 30, unit: 'MINUTES')
            }
            steps {
                input message: 'Approve deployment to AWS EC2?', ok: 'Deploy'
            }
        }

        stage('Deploy to AWS EC2') {
            when {
                expression {
                    return !env.CHANGE_ID && (!env.BRANCH_NAME || env.BRANCH_NAME == 'main' || env.BRANCH_NAME == 'develop')
                }
            }
            steps {
                script {
                    def credentialsBound = false
                    try {
                        withCredentials([
                            string(credentialsId: 'ec2-host', variable: 'EC2_HOST'),
                            string(credentialsId: 'ec2-user', variable: 'EC2_USER'),
                            string(credentialsId: 'ec2-ssh-key', variable: 'EC2_SSH_KEY')
                        ]) {
                            credentialsBound = true
                            sh '''#!/usr/bin/env bash
                                set -euo pipefail
                                SSH_KEY_FILE="$(mktemp)"
                                trap 'rm -f "$SSH_KEY_FILE"' EXIT
                                printf '%s\n' "$EC2_SSH_KEY" > "$SSH_KEY_FILE"
                                chmod 600 "$SSH_KEY_FILE"

                                ssh -i "$SSH_KEY_FILE" -o BatchMode=yes -o StrictHostKeyChecking=accept-new \
                                    "${EC2_USER}@${EC2_HOST}" 'mkdir -p ~/aspirra'

                                scp -i "$SSH_KEY_FILE" -o BatchMode=yes -o StrictHostKeyChecking=accept-new \
                                    docker-compose.prod.yml "${EC2_USER}@${EC2_HOST}:~/aspirra/docker-compose.prod.yml"

                                ssh -i "$SSH_KEY_FILE" -o BatchMode=yes -o StrictHostKeyChecking=accept-new \
                                    "${EC2_USER}@${EC2_HOST}" bash -s <<'EOF'
                                set -euo pipefail
                                cd ~/aspirra
                                docker compose -f docker-compose.prod.yml pull
                                docker compose -f docker-compose.prod.yml up -d --remove-orphans

                                for port in 5011 5012 5013 5014 5015 5016 5017 5018; do
                                    ok=0
                                    for attempt in $(seq 1 20); do
                                        if curl -fsS --max-time 3 "http://127.0.0.1:${port}/health" >/dev/null; then
                                            ok=1
                                            break
                                        fi
                                        sleep 3
                                    done
                                    if [ "$ok" -ne 1 ]; then
                                        echo "Health check failed on port ${port}" >&2
                                        docker compose -f docker-compose.prod.yml ps >&2
                                        exit 1
                                    fi
                                    echo "Service on port ${port} is healthy"
                                done
                                EOF
                            '''.stripIndent()
                        }
                    } catch (e) {
                        if (credentialsBound) {
                            throw e
                        } else {
                            echo "Skipping EC2 deployment: required Jenkins credentials ('ec2-host', 'ec2-user', 'ec2-ssh-key') are not configured (${e.message})."
                        }
                    }
                }
            }
        }
    }

    post {
        always {
            echo "Pipeline result: ${currentBuild.result ?: 'SUCCESS'}"
        }
    }
}
