pipeline {
  agent any
  stages {
    stage('Set up venv & install dependencies') {
      steps {
        sh '''
          python3 -m venv venv
          . venv/bin/activate
          pip install --upgrade pip
          pip install -r requirements.txt
        '''
      }
    }
    stage('Run tests') {
      steps {
        sh '''
          . venv/bin/activate
          mkdir -p reports
          pytest --junitxml=reports/results.xml -q
        '''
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
