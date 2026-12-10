pipeline {
  agent any
  triggers { githubPush() }
  stages {
    stage('Pull') {
      steps { checkout scm }
    }
    stage('Install and Test') {
      steps {
        sh '''
          python3 -m venv .venv
          .venv/bin/pip install -r requirements.txt pytest
          .venv/bin/python -m pytest -q
        '''
      }
    }
    stage('Deploy') {
      steps {
        sh '''sudo -u deploy -H /usr/bin/bash -s <<'EOF'
set -e
cd /home/deploy/flask-app
git fetch origin main
git reset --hard origin/main
venv/bin/pip install -r requirements.txt
pm2 restart flask-app
pm2 save
EOF'''
      }
    }
  }
}
