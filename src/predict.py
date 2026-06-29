import joblib
import numpy as np
import logging
from src import config

logging.basicConfig(filename="logs/logs.txt", level=logging.INFO)

model = joblib.load(config.MODEL_PATH)

def predict(data):
    data = np.array(data).reshape(1, -1)

    pred = model.predict(data)[0]
    prob = model.predict_proba(data)[0][pred]

    logging.info(f"Input: {data.tolist()} -> Pred: {pred}")

    return ("Approved" if pred == 1 else "Rejected", round(prob*100,2))