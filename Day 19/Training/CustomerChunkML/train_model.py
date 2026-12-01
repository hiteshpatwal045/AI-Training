import os
import logging
import pandas as pd
import joblib
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.model_selection import (
    train_test_split,
    GridSearchCV,
    StratifiedKFold
)
from sklearn.preprocessing import StandardScaler, OneHotEncoder
from sklearn.impute import SimpleImputer
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
from sklearn.linear_model import LogisticRegression
from sklearn.tree import DecisionTreeClassifier
from sklearn.metrics import (
    accuracy_score, precision_score, recall_score,
    f1_score, roc_auc_score, classification_report,
    confusion_matrix, RocCurveDisplay
)
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s")
os.makedirs("models", exist_ok=True)

# Step 2: Load and Clean Customer Data
df = pd.read_csv("data/customers.csv")
logging.info("Dataset loaded successfully")
print(df.head())
print(df.info())
print(df.isnull().sum())

print("Duplicate records:", df.duplicated().sum())
df = df.drop_duplicates()
df = df.dropna(subset=["Churn"])

df.to_csv("data/cleaned_customers.csv", index=False)
print(df["Churn"].value_counts())

# Step 3: Exploratory Data Analysis
sns.countplot(data=df, x="Churn")
plt.title("Customer Churn Distribution")
plt.show()

# Step 4: Separate Independent and Dependent Variables
X = df.drop(columns=["CustomerID", "Churn"])
y = df["Churn"]
print("Independent Variables:")
print(X.columns)
print("Target Variable:")
print(y.head())

# Step 5: Split Training and Testing Data
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.20,
    random_state=42,
    stratify=y
)
print("Training Records:", X_train.shape)
print("Testing Records:", X_test.shape)


# Step 6: Create a Data Preprocessing Pipeline
# -------------------------------------------------
numeric_features = [
    "Age", "MonthlyCharges", "TenureMonths", "Complaints",
    "SupportCalls", "PaymentDelayDays", "SatisfactionScore"]
 
 
categorical_features = ["ContractType", "InternetService"]
 
 
numeric_pipeline = Pipeline([
    ("imputer", SimpleImputer(strategy="median")),
    ("scaler", StandardScaler())])
 
 
categorical_pipeline = Pipeline([
    ("imputer", SimpleImputer(strategy="most_frequent")),
    ("encoder", OneHotEncoder(handle_unknown="ignore"))])
 
 
preprocessor = ColumnTransformer([
    ("numeric", numeric_pipeline, numeric_features),
    ("categorical", categorical_pipeline, categorical_features)])

# Step 7: Implement Logistic Regression
# ------------------------------------------
logistic_pipeline = Pipeline([
 
    ("preprocessor", preprocessor),
 
    ("classifier", LogisticRegression(
        max_iter=1000,
        random_state=42
    ))
 
])
 
logistic_params = {
 
    "classifier__C": [
        0.01, 0.1, 1, 10
    ],
 
    "classifier__class_weight": [
        None, "balanced"
    ]
}
 
# Step 8: Implement Decision Tree Classifier
# -------------------------------------------------
tree_pipeline = Pipeline([
 
    ("preprocessor", preprocessor),
 
    ("classifier", DecisionTreeClassifier(
        random_state=42
    ))
 
])
 
tree_params = {
 
    "classifier__criterion": [
        "gini", "entropy"
    ],
 
    "classifier__max_depth": [
        3, 5, 8, 10
    ],
 
    "classifier__min_samples_split": [
        5, 10, 20
    ],
 
    "classifier__min_samples_leaf": [
        5, 10
    ],
 
    "classifier__class_weight": [
        None, "balanced"
    ]
}


# Step 9: Hyperparameter Tuning and Cross-Validation
cv = StratifiedKFold(
    n_splits=5,
    shuffle=True,
    random_state=42
)
 
logistic_search = GridSearchCV(
 
    estimator=logistic_pipeline,
 
    param_grid=logistic_params,
 
    cv=cv,
 
    scoring="roc_auc",
 
    n_jobs=-1
 
)
 
tree_search = GridSearchCV(
 
    estimator=tree_pipeline,
 
    param_grid=tree_params,
 
    cv=cv,
 
    scoring="roc_auc",
 
    n_jobs=-1
 
)
 
logging.info("Training Logistic Regression")
 
logistic_search.fit(X_train, y_train)
 
logging.info("Training Decision Tree")
 
tree_search.fit(X_train, y_train)
 
print("Best Logistic Parameters:")
 
print(logistic_search.best_params_)
 
print("Best Decision Tree Parameters:")
 
print(tree_search.best_params_)


#  Model Evaluation
# Step 10: Create a Reusable Evaluation Function
def evaluate_model(model, model_name):
 
    predictions = model.predict(X_test)
 
    probabilities = model.predict_proba(
        X_test
    )[:, 1]
 
    metrics = {
 
        "Model": model_name,
 
        "Accuracy": accuracy_score(
            y_test, predictions
        ),
 
        "Precision": precision_score(
            y_test, predictions,
            zero_division=0
        ),
 
        "Recall": recall_score(
            y_test, predictions,
            zero_division=0
        ),
 
        "F1Score": f1_score(
            y_test, predictions,
            zero_division=0
        ),
 
        "ROC_AUC": roc_auc_score(
            y_test, probabilities
        )
    }
 
    print(f"\n{model_name}")
 
    print(classification_report(
        y_test,
        predictions,
        zero_division=0
    ))
 
    cm = confusion_matrix(
        y_test, predictions
    )
 
    sns.heatmap(
        cm,
        annot=True,
        fmt="d",
        cmap="Blues"
    )
 
    plt.title(
        f"{model_name} - Confusion Matrix"
    )
 
    plt.xlabel("Predicted")
 
    plt.ylabel("Actual")
 
    plt.show()
 
    return metrics
logistic_metrics = evaluate_model(
 
    logistic_search.best_estimator_,
 
    "Logistic Regression"
 
)
 
tree_metrics = evaluate_model(
 
    tree_search.best_estimator_,
 
    "Decision Tree"
 
)
 
results = pd.DataFrame([
 
    logistic_metrics,
 
    tree_metrics
 
])
 
print("\nModel Comparison")
 
print(results.round(4))
 
results.to_csv(
    "data/model_comparison.csv",
    index=False
)
 