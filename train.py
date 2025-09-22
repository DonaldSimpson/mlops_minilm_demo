import pandas as pd
from sentence_transformers import SentenceTransformer
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score
import mlflow
import mlflow.sklearn

# --- Step 1: Dataset ---
data = {
    "text": [
        "brakes worn and squealing",
        "oil leak around engine",
        "windscreen crack",
        "tyres in good condition",
        "brakes recently replaced",
        "engine running smoothly"
    ],
    "label": [0, 0, 0, 1, 1, 1]  # 0 = fail, 1 = pass
}
df = pd.DataFrame(data)

# --- Step 2: Embeddings ---
model = SentenceTransformer("all-MiniLM-L6-v2")
X = model.encode(df["text"].tolist())
y = df["label"]

# --- Step 3: Train/Test Split + Model ---
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.3, random_state=42)

clf = LogisticRegression(max_iter=1000)
clf.fit(X_train, y_train)
y_pred = clf.predict(X_test)
acc = accuracy_score(y_test, y_pred)

print(f"Accuracy: {acc:.2f}")

# --- Step 4: Log with MLflow ---
mlflow.set_experiment("MiniLM_MOT_demo")

with mlflow.start_run():
    mlflow.log_param("model_type", "LogisticRegression")
    mlflow.log_param("embedding_model", "all-MiniLM-L6-v2")
    mlflow.log_metric("accuracy", acc)
    mlflow.sklearn.log_model(clf, "model")
