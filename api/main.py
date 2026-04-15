from fastapi import FastAPI
import pandas as pd

app = FastAPI()

df = pd.read_csv("output/pandas_output.csv")

@app.get("/")
def home():
    return "G2P API running"

@app.get("/genes")
def get_genes():
    return df.to_dict(orient='records')
