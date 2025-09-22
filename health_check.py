#!/usr/bin/env python3
"""
Health check script for the MLOps demo environment.
Verifies that all required dependencies are properly installed and accessible.
"""

import sys
import importlib
import traceback

def check_import(module_name, package_name=None):
    """Check if a module can be imported successfully."""
    try:
        importlib.import_module(module_name)
        print(f"✅ {package_name or module_name} - OK")
        return True
    except ImportError as e:
        print(f"❌ {package_name or module_name} - FAILED: {e}")
        return False
    except Exception as e:
        print(f"⚠️  {package_name or module_name} - WARNING: {e}")
        return False

def main():
    """Run health checks for all required dependencies."""
    print("🔍 Running MLOps Demo Health Check...")
    print("=" * 50)
    
    # Core Python libraries
    core_modules = [
        ("pandas", "pandas"),
        ("numpy", "numpy"),
        ("sklearn", "scikit-learn"),
    ]
    
    # MLflow and dependencies
    mlflow_modules = [
        ("mlflow", "mlflow"),
        ("google.protobuf", "protobuf"),
    ]
    
    # Hugging Face ecosystem
    hf_modules = [
        ("sentence_transformers", "sentence-transformers"),
        ("transformers", "transformers"),
        ("huggingface_hub", "huggingface-hub"),
        ("tokenizers", "tokenizers"),
        ("torch", "torch"),
    ]
    
    # Additional dependencies
    other_modules = [
        ("requests", "requests"),
        ("tqdm", "tqdm"),
    ]
    
    all_modules = [
        ("Core Libraries", core_modules),
        ("MLflow & Dependencies", mlflow_modules),
        ("Hugging Face Ecosystem", hf_modules),
        ("Additional Dependencies", other_modules),
    ]
    
    total_checks = 0
    passed_checks = 0
    
    for category, modules in all_modules:
        print(f"\n📦 {category}:")
        for module_name, package_name in modules:
            total_checks += 1
            if check_import(module_name, package_name):
                passed_checks += 1
    
    print("\n" + "=" * 50)
    print(f"📊 Health Check Summary: {passed_checks}/{total_checks} checks passed")
    
    if passed_checks == total_checks:
        print("🎉 All dependencies are properly installed!")
        print("✅ Environment is ready for the MLOps demo")
        return 0
    else:
        print("⚠️  Some dependencies are missing or have issues")
        print("💡 Try running: pip install -r requirements.txt")
        return 1

if __name__ == "__main__":
    try:
        exit_code = main()
        sys.exit(exit_code)
    except Exception as e:
        print(f"💥 Health check failed with error: {e}")
        traceback.print_exc()
        sys.exit(1)
