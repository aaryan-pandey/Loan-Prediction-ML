import pandas as pd

def load_data(path):
    return pd.read_csv(path)

def preprocess_data(df):
    df = df.copy()

    if 'Loan_ID' in df.columns:
        df = df.drop('Loan_ID', axis=1)

    # Fill missing values
    for col in ['Gender','Married','Dependents','Self_Employed']:
        df[col] = df[col].fillna(df[col].mode()[0])

    df['LoanAmount'] = df['LoanAmount'].fillna(df['LoanAmount'].median())
    df['Loan_Amount_Term'] = df['Loan_Amount_Term'].fillna(df['Loan_Amount_Term'].mode()[0])
    df['Credit_History'] = df['Credit_History'].fillna(df['Credit_History'].mode()[0])

    # Convert Dependents
    df['Dependents'] = df['Dependents'].replace('3+', 3)
    df['Dependents'] = pd.to_numeric(df['Dependents'], errors='coerce').fillna(0).astype(int)

    # Encoding
    df['Gender'] = df['Gender'].map({'Male':1,'Female':0})
    df['Married'] = df['Married'].map({'Yes':1,'No':0})
    df['Education'] = df['Education'].map({'Graduate':1,'Not Graduate':0})
    df['Self_Employed'] = df['Self_Employed'].map({'Yes':1,'No':0})
    df['Property_Area'] = df['Property_Area'].map({'Urban':2,'Semiurban':1,'Rural':0})

    # Target
    df['Loan_Status'] = df['Loan_Status'].map({'Y':1,'N':0}).fillna(0).astype(int)

    return df