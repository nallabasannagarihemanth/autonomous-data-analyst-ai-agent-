from fastapi import FastAPI, UploadFile
import pandas as pd
from sklearn.ensemble import IsolationForest
from langchain_community.llms import Ollama

app = FastAPI()

llm = Ollama(model="tinyllama")

def clean_data(df):
    df = df.drop_duplicates()
    df = df.fillna(method='ffill')
    return df

def generate_kpis(df):
    kpis = {}
    if 'revenue' in df.columns:
        kpis['total_revenue'] = float(df['revenue'].sum())
        kpis['avg_revenue'] = float(df['revenue'].mean())
    return kpis

def detect_anomalies(df):
    if 'revenue' in df.columns:
        model = IsolationForest()
        df['anomaly'] = model.fit_predict(df[['revenue']])
    return df

def generate_insights(kpis):
    prompt = f"""
    You are a business analyst.
    KPIs: {kpis}
    Give insights and recommendations.
    """
    return llm.invoke(prompt)

@app.post("/analyze")
async def analyze(file: UploadFile):
    df = pd.read_csv(file.file)

    df = clean_data(df)
    kpis = generate_kpis(df)
    df = detect_anomalies(df)

    insights = generate_insights(kpis)

    return {"kpis": kpis, "insights": insights} 