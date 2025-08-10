pipeline {
  agent any
  stages {
    stage('Install dependencies') {
      steps {
        sh '''
          python3 -m pip install --upgrade pip || true
          python3 -m pip install -r requirements.txt
        '''
      }
    }
    stage('Run tests') {
      steps {
        sh 'mkdir -p reports'
        sh 'python3 -m pytest --junitxml=reports/results.xml -q'
      }
    }
  }
  post {
    always {
      junit allowEmptyResults: true, testResults: 'reports/results.xml'
      archiveArtifacts artifacts: 'reports/**', allowEmptyArchive: true
    }
  }
}