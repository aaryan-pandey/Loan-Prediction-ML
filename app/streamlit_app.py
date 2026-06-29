import streamlit as st
import requests

st.title("🏦 Loan Prediction System")

url = "http://127.0.0.1:8000/predict"

gender = st.selectbox("Gender", ["Male","Female"])
gender = 1 if gender=="Male" else 0

married = st.selectbox("Married", ["Yes","No"])
married = 1 if married=="Yes" else 0

dependents = st.selectbox("Dependents",[0,1,2,3])
education = st.selectbox("Education",["Graduate","Not Graduate"])
education = 1 if education=="Graduate" else 0

self_emp = st.selectbox("Self Employed",["Yes","No"])
self_emp = 1 if self_emp=="Yes" else 0

ai = st.number_input("Applicant Income")
ci = st.number_input("Coapplicant Income")
la = st.number_input("Loan Amount")
lt = st.number_input("Loan Term")
ch = st.selectbox("Credit History",[1.0,0.0])
pa = st.selectbox("Property Area",[0,1,2])

if st.button("Predict"):
    data = {
        "Gender":gender,"Married":married,"Dependents":dependents,
        "Education":education,"Self_Employed":self_emp,
        "ApplicantIncome":ai,"CoapplicantIncome":ci,
        "LoanAmount":la,"Loan_Amount_Term":lt,
        "Credit_History":ch,"Property_Area":pa
    }

    try:
        res = requests.post(url,json=data).json()
        st.success(res["Loan Status"])
        st.info(f"Confidence: {res['Confidence']}%")
    except:
        st.error("API not running")