from fastapi import FastAPI
from pydantic import BaseModel
import joblib
import pandas as pd

# iniciar app
app = FastAPI()

# cargar modelo y encoder
model = joblib.load("app/model.pkl")
le = joblib.load("app/label_encoder.pkl")


# esquema de entrada (VALIDACIÓN)
class InputData(BaseModel):
    CIF: float
    FOB: float
    AJUSTE: float
    CODIGO_ADUANA: int
    YEAR: int


# endpoint base
@app.get("/")
def home():
    return {"message": "ML API funcionando 🚀"}


# endpoint predicción
@app.post("/predict")
def predict(data: InputData):

    try:
        # convertir a dataframe
        df = pd.DataFrame([data.dict()])

        # feature engineering
        df["FOB_CIF_RATIO"] = df["FOB"] / df["CIF"]

        FEATURES = [
            "CIF",
            "FOB",
            "AJUSTE",
            "CODIGO_ADUANA",
            "YEAR",
            "FOB_CIF_RATIO"
        ]

        X = df[FEATURES]

        # predicción
        pred = model.predict(X)

        # convertir a etiqueta
        result = le.inverse_transform(pred)

        return {"prediction": result[0]}

    except Exception as e:
        return {"error": str(e)}