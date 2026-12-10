from fastapi import FastAPI
from pydantic import BaseModel, Field
from typing import Literal
import pandas as pd
import joblib
import socket

app = FastAPI(
    title="Insurance Cost Prediction API"
)

model = joblib.load(
    "model/insurance_model.pkl"
)


class InsuranceInput(BaseModel):
    age: int = Field(..., ge=18, le=100)
    sex: Literal["male", "female"]
    bmi: float = Field(..., ge=10, le=60)
    children: int = Field(..., ge=0, le=10)
    smoker: Literal["yes", "no"]
    region: Literal[
        "northeast", "northwest",
        "southeast", "southwest"
    ]


@app.get("/")
def root():
    return {
        "status": "online",
        "message": "Insurance Prediction API Running",
        "served_by_host": socket.gethostname()
    }


@app.post("/predict")
def predict(data: InsuranceInput):

    df = pd.DataFrame([{
        "age": data.age,
        "sex": data.sex,
        "bmi": data.bmi,
        "children": data.children,
        "smoker": data.smoker,
        "region": data.region
    }])

    prediction = model.predict(df)[0]

    return {
        "status": "success",
        "estimated_charge": round(float(prediction), 2),
        "served_by_host": socket.gethostname()
    }
