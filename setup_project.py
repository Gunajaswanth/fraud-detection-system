"""
Setup script for Fraud Detection System project structure
Run this after downloading all bootstrap files (README, requirements.txt, etc.)
"""

import os
from pathlib import Path

def create_directory_structure():
    """Create all project directories"""
    
    directories = [
        # Source code
        "src/config",
        "src/data",
        "src/features",
        "src/models",
        "src/serving",
        "src/monitoring",
        "src/explainability",
        "src/utils",
        
        # Tests
        "tests/unit",
        "tests/integration",
        
        # Notebooks and documentation
        "notebooks",
        "docs",
        
        # Infrastructure
        "docker",
        "kubernetes",
        
        # Configuration and scripts
        "configs",
        "scripts",
        
        # Data directories
        "data/raw",
        "data/processed",
        "data/external",
        
        # Models
        "models",
        
        # Monitoring
        "monitoring/grafana/dashboards",
        "monitoring/grafana/provisioning",
    ]
    
    print("🚀 Creating directory structure...\n")
    
    for directory in directories:
        path = Path(directory)
        path.mkdir(parents=True, exist_ok=True)
        print(f"✅ Created: {directory}")
    
    print("\n✨ Directory structure created successfully!\n")


def create_init_files():
    """Create __init__.py files for Python packages"""
    
    init_files = [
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
        "tests/integration/__init__.py",
    ]
    
    print("📝 Creating Python package files...\n")
    
    for init_file in init_files:
        path = Path(init_file)
        path.touch(exist_ok=True)
        print(f"✅ Created: {init_file}")
    
    print("\n✨ Package files created successfully!\n")


def create_gitkeep_files():
    """Create .gitkeep files for empty directories"""
    
    gitkeep_files = [
        "data/raw/.gitkeep",
        "data/processed/.gitkeep",
        "data/external/.gitkeep",
        "models/.gitkeep",
    ]
    
    print("🔖 Creating .gitkeep files...\n")
    
    for gitkeep in gitkeep_files:
        path = Path(gitkeep)
        path.touch(exist_ok=True)
        print(f"✅ Created: {gitkeep}")
    
    print("\n✨ .gitkeep files created successfully!\n")


def create_config_files():
    """Create configuration files"""
    
    print("⚙️  Creating configuration files...\n")
    
    # Create config.yaml
    config_content = """# Configuration for fraud detection system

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
"""
    
    with open("configs/config.yaml", "w") as f:
        f.write(config_content)
    print("✅ Created: configs/config.yaml")
    
    # Create prometheus.yml
    prometheus_content = """global:
  scrape_interval: 15s
  evaluation_interval: 15s

scrape_configs:
  - job_name: 'fraud-detection-api'
    static_configs:
      - targets: ['api:8000']
"""
    
    with open("monitoring/prometheus.yml", "w") as f:
        f.write(prometheus_content)
    print("✅ Created: monitoring/prometheus.yml")
    
    # Create pytest.ini
    pytest_content = """[pytest]
testpaths = tests
python_files = test_*.py
python_classes = Test*
python_functions = test_*
addopts = 
    -v
    --cov=src
    --cov-report=html
    --cov-report=term-missing
"""
    
    with open("pytest.ini", "w") as f:
        f.write(pytest_content)
    print("✅ Created: pytest.ini")
    
    print("\n✨ Configuration files created successfully!\n")


def verify_bootstrap_files():
    """Verify that bootstrap files are present"""
    
    required_files = [
        "README.md",
        "docker-compose.yml",
        "requirements.txt",
        "requirements-dev.txt",
        ".gitignore"
    ]
    
    print("🔍 Verifying bootstrap files...\n")
    
    missing_files = []
    for file in required_files:
        if Path(file).exists():
            print(f"✅ Found: {file}")
        else:
            print(f"❌ Missing: {file}")
            missing_files.append(file)
    
    if missing_files:
        print(f"\n⚠️  Warning: {len(missing_files)} file(s) missing!")
        print("Please ensure you've saved these files to the project root.")
    else:
        print("\n✨ All bootstrap files present!\n")
    
    return len(missing_files) == 0


def print_next_steps():
    """Print next steps for the user"""
    
    print("\n" + "="*60)
    print("🎉 PROJECT STRUCTURE SETUP COMPLETE!")
    print("="*60)
    
    print("\n📋 Next Steps:\n")
    print("1️⃣  Install dependencies:")
    print("   pip install --upgrade pip")
    print("   pip install -r requirements.txt\n")
    
    print("2️⃣  Install dev dependencies (optional):")
    print("   pip install -r requirements-dev.txt\n")
    
    print("3️⃣  Start Docker services:")
    print("   docker-compose up -d\n")
    
    print("4️⃣  Verify Docker services:")
    print("   docker-compose ps\n")
    
    print("5️⃣  Make your first commit:")
    print("   git add .")
    print('   git commit -m "Initial project setup"\n')
    
    print("="*60)
    print("📚 You're ready to start Week 1 development!")
    print("="*60)


def main():
    """Main setup function"""
    
    print("\n" + "="*60)
    print("🚀 FRAUD DETECTION SYSTEM - PROJECT SETUP")
    print("="*60 + "\n")
    
    # Verify we're in the right directory
    current_dir = Path.cwd()
    print(f"📂 Current directory: {current_dir}\n")
    
    # Verify bootstrap files
    all_files_present = verify_bootstrap_files()
    
    if not all_files_present:
        response = input("\nSome files are missing. Continue anyway? (y/n): ")
        if response.lower() != 'y':
            print("\n❌ Setup cancelled. Please download all required files first.")
            return
    
    print("\n")
    
    # Create structure
    create_directory_structure()
    create_init_files()
    create_gitkeep_files()
    create_config_files()
    
    # Print next steps
    print_next_steps()


if __name__ == "__main__":
    main()
