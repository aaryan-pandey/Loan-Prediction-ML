from fastapi import FastAPI
from pydantic import BaseModel
from src.predict import predict

app = FastAPI()

class LoanData(BaseModel):
    Gender:int
    Married:int
    Dependents:int
    Education:int
    Self_Employed:int
    ApplicantIncome:float
    CoapplicantIncome:float
    LoanAmount:float
    Loan_Amount_Term:float
    Credit_History:float
    Property_Area:int

@app.get("/")
def home():
    return {"message":"API Running"}

@app.post("/predict")
def get_prediction(data:LoanData):
    if data.ApplicantIncome < 0:
        return {"error":"Invalid income"}

    result, confidence = predict(list(data.dict().values()))
    return {"Loan Status":result,"Confidence":confidence}