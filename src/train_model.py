import joblib
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
import config

from data_preprocessing import load_data, preprocess_data
from evaluate import evaluate

def train():
    df = load_data(config.DATA_PATH)
    df = preprocess_data(df)

    X = df.drop('Loan_Status', axis=1)
    y = df['Loan_Status']

    print("Target:", y.unique())

    X_train, X_test, y_train, y_test = train_test_split(
        X, y,
        test_size=config.TEST_SIZE,
        random_state=config.RANDOM_STATE
    )

    model = RandomForestClassifier(n_estimators=100, random_state=42)

    try:
        model.fit(X_train, y_train)
    except Exception as e:
        print("Training error:", e)
        return

    # Evaluation
    evaluate(model, X_test, y_test)

    # Feature Importance
    fi = pd.DataFrame({
        "Feature": X.columns,
        "Importance": model.feature_importances_
    }).sort_values(by="Importance", ascending=False)

    print("\n🔥 Feature Importance:\n", fi)

    joblib.dump(model, config.MODEL_PATH)
    print("✅ Model saved!")

if __name__ == "__main__":
    train()