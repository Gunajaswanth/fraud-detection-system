# Setup script for project structure
Write-Host "Creating project structure for Fraud Detection System..." -ForegroundColor Green

# Create main source directories
$directories = @(
    "src",
    "src/config",
    "src/data",
    "src/features",
    "src/models",
    "src/serving",
    "src/monitoring",
    "src/explainability",
    "src/utils",
    "tests",
    "tests/unit",
    "tests/integration",
    "notebooks",
    "docker",
    "kubernetes",
    "configs",
    "scripts",
    "docs",
    "data",
    "data/raw",
    "data/processed",
    "data/external",
    "models",
    "monitoring",
    "monitoring/grafana",
    "monitoring/grafana/dashboards",
    "monitoring/grafana/provisioning"
)

foreach ($dir in $directories) {
    if (-not (Test-Path $dir)) {
        New-Item -ItemType Directory -Path $dir -Force | Out-Null
        Write-Host "✓ Created $dir" -ForegroundColor Cyan
    } else {
        Write-Host "○ $dir already exists" -ForegroundColor Yellow
    }
}

# Create __init__.py files for Python packages
$initFiles = @(
    "src/__init__.py",
    "src/config/__init__.py",
    "src/data/__init__.py",
    "src/features/__init__.py",
    "src/models/__init__.py",
    "src/serving/__init__.py",
    "src/monitoring/__init__.py",
    "src/explainability/__init__.py",
    "src/utils/__init__.py",
    "tests/__init__.py",
    "tests/unit/__init__.py",
    "tests/integration/__init__.py"
)

foreach ($file in $initFiles) {
    if (-not (Test-Path $file)) {
        New-Item -ItemType File -Path $file -Force | Out-Null
        Write-Host "✓ Created $file" -ForegroundColor Cyan
    }
}

# Create .gitkeep files for data directories
$gitkeepFiles = @(
    "data/raw/.gitkeep",
    "data/processed/.gitkeep",
    "data/external/.gitkeep",
    "models/.gitkeep"
)

foreach ($file in $gitkeepFiles) {
    if (-not (Test-Path $file)) {
        New-Item -ItemType File -Path $file -Force | Out-Null
        Write-Host "✓ Created $file" -ForegroundColor Cyan
    }
}

# Create placeholder config files
$configContent = @"
# Configuration for fraud detection system

kafka:
  bootstrap_servers: localhost:9092
  topic: transactions

redis:
  host: localhost
  port: 6379

database:
  url: postgresql://fraud_user:fraud_password@localhost:5432/fraud_db

model:
  path: models/fraud_model.pkl
  threshold: 0.5

api:
  host: 0.0.0.0
  port: 8000
"@

Set-Content -Path "configs/config.yaml" -Value $configContent
Write-Host "✓ Created configs/config.yaml" -ForegroundColor Green

# Create prometheus config
$prometheusContent = @"
global:
  scrape_interval: 15s
  evaluation_interval: 15s

scrape_configs:
  - job_name: 'fraud-detection-api'
    static_configs:
      - targets: ['api:8000']
"@

Set-Content -Path "monitoring/prometheus.yml" -Value $prometheusContent
Write-Host "✓ Created monitoring/prometheus.yml" -ForegroundColor Green

# Create pytest configuration
$pytestContent = @"
[pytest]
testpaths = tests
python_files = test_*.py
python_classes = Test*
python_functions = test_*
addopts = 
    -v
    --cov=src
    --cov-report=html
    --cov-report=term-missing
"@

Set-Content -Path "pytest.ini" -Value $pytestContent
Write-Host "✓ Created pytest.ini" -ForegroundColor Green

Write-Host "`nProject structure created successfully!" -ForegroundColor Green
Write-Host "`nNext steps:" -ForegroundColor Yellow
Write-Host "1. Install dependencies: pip install -r requirements.txt" -ForegroundColor White
Write-Host "2. Start Docker services: docker-compose up -d" -ForegroundColor White
Write-Host "3. Begin implementing src/data/kafka_producer.py" -ForegroundColor White
