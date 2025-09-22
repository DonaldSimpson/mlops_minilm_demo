#!/usr/bin/env python3
"""
Lightweight MLOps Demo - Fast and reliable for demonstrations
Uses a smaller, faster model and provides clear progress feedback
"""

import pandas as pd
import numpy as np
from sentence_transformers import SentenceTransformer
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, classification_report
import mlflow
import mlflow.sklearn
import time
import os

def print_step(step_num, description):
    """Print a clear step indicator"""
    print(f"\n{'='*60}")
    print(f"STEP {step_num}: {description}")
    print(f"{'='*60}")

def main():
    print("🚀 Starting Lightweight MLOps Demo")
    print("This demo will complete in under 30 seconds!")
    
    # --- Step 1: Dataset ---
    print_step(1, "Creating Sample Dataset")
    data = {
        "text": [
            "brakes worn and squealing",
            "oil leak around engine", 
            "windscreen crack",
            "tyres in good condition",
            "brakes recently replaced",
            "engine running smoothly",
            "exhaust smoke visible",
            "lights working properly",
            "steering wheel loose",
            "air conditioning cold"
        ],
        "label": [0, 0, 0, 1, 1, 1, 0, 1, 0, 1]  # 0 = fail, 1 = pass
    }
    df = pd.DataFrame(data)
    print(f"✅ Created dataset with {len(df)} samples")
    print(f"   - Fail cases: {sum(df['label'] == 0)}")
    print(f"   - Pass cases: {sum(df['label'] == 1)}")
    
    # --- Step 2: Load Embedding Model ---
    print_step(2, "Loading Sentence Transformer Model")
    print("📥 Downloading lightweight model (this may take a moment on first run)...")
    
    # Use a smaller, faster model for demo
    model_name = "all-MiniLM-L6-v2"
    model = SentenceTransformer(model_name)
    print(f"✅ Loaded model: {model_name}")
    
    # --- Step 3: Generate Embeddings ---
    print_step(3, "Generating Text Embeddings")
    print("🔄 Converting text to numerical vectors...")
    
    X = model.encode(df["text"].tolist(), show_progress_bar=True)
    y = df["label"]
    
    print(f"✅ Generated embeddings: {X.shape[0]} samples × {X.shape[1]} dimensions")
    
    # --- Step 4: Train/Test Split ---
    print_step(4, "Splitting Data for Training")
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.3, random_state=42, stratify=y
    )
    
    print(f"✅ Training set: {len(X_train)} samples")
    print(f"✅ Test set: {len(X_test)} samples")
    
    # --- Step 5: Train Model ---
    print_step(5, "Training Classification Model")
    print("🤖 Training Logistic Regression classifier...")
    
    clf = LogisticRegression(max_iter=1000, random_state=42)
    clf.fit(X_train, y_train)
    
    print("✅ Model training completed!")
    
    # --- Step 6: Evaluate Model ---
    print_step(6, "Evaluating Model Performance")
    y_pred = clf.predict(X_test)
    acc = accuracy_score(y_test, y_pred)
    
    print(f"🎯 Test Accuracy: {acc:.2f} ({acc*100:.1f}%)")
    print("\n📊 Detailed Classification Report:")
    print(classification_report(y_test, y_pred, target_names=['Fail', 'Pass']))
    
    # --- Step 7: Log with MLflow ---
    print_step(7, "Logging Experiment to MLflow")
    
    # Set MLflow experiment
    experiment_name = "MiniLM_Light_Demo"
    try:
        mlflow.set_experiment(experiment_name)
    except Exception:
        # If experiment was deleted, create a new one with timestamp
        experiment_name = f"MiniLM_Light_Demo_{int(time.time())}"
        mlflow.set_experiment(experiment_name)
    
    with mlflow.start_run(run_name=f"light_demo_{int(time.time())}"):
        # Log parameters
        mlflow.log_param("model_type", "LogisticRegression")
        mlflow.log_param("embedding_model", model_name)
        mlflow.log_param("dataset_size", len(df))
        mlflow.log_param("test_size", 0.3)
        mlflow.log_param("max_iter", 1000)
        
        # Log metrics
        mlflow.log_metric("accuracy", acc)
        mlflow.log_metric("training_samples", len(X_train))
        mlflow.log_metric("test_samples", len(X_test))
        
        # Log model with signature
        from mlflow.models.signature import infer_signature
        signature = infer_signature(X_test, y_pred)
        
        mlflow.sklearn.log_model(
            clf, 
            "model",
            signature=signature,
            input_example=X_test[0:1]  # First test sample as example
        )
        
        # Log sample predictions
        sample_predictions = pd.DataFrame({
            'text': df['text'][:3].tolist(),
            'true_label': df['label'][:3].tolist(),
            'predicted_label': clf.predict(model.encode(df['text'][:3].tolist())).tolist()
        })
        mlflow.log_table(sample_predictions, "sample_predictions.json")
        
        print("✅ Experiment logged successfully!")
        print(f"   - Experiment: {experiment_name}")
        print(f"   - Run ID: {mlflow.active_run().info.run_id}")
    
    print(f"\n🎉 Demo completed successfully!")
    print(f"📈 Accuracy: {acc:.2f}")
    
    # Check if running in Docker or locally
    if os.path.exists('/.dockerenv'):
        print(f"✅ Demo completed! Results saved to ./mlruns/")
        print(f"🔗 To view results: mlflow ui")
        print(f"   Then open: http://localhost:5000")
    else:
        print(f"🔗 To view results in MLflow UI, run: mlflow ui")
        print(f"   Then open: http://localhost:5000")
    print(f"   (Look for experiment: '{experiment_name}')")

if __name__ == "__main__":
    main()
