import joblib
import pandas as pd
from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI(title="House Price Prediction API")
model = joblib.load("model.joblib")


class House(BaseModel):
    MedInc: float    # area's median income, in $10,000s
    HouseAge: float  # median house age, in years
    AveRooms: float  # average number of rooms


@app.get("/")
def home():
    return {"message": "API is running"}


@app.post("/predict")
def predict(house: House):
    X = pd.DataFrame([house.model_dump()])
    price = model.predict(X)[0] * 100000
    return {"predicted_price_usd": round(float(price), 2)}
