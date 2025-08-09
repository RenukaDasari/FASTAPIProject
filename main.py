from fastapi import FastAPI
from pydantic import BaseModel        
from model import model               
import uvicorn

from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def read_root():
    return {"message": "Hello, FastAPI!"}
# to install something we have activate environment \myenv\Scripts\activate.bat
#uvicorn main:app --reload
#Uvicorn running on http://127.0.0.1:8000
#http://127.0.0.1:8000/docs

class InputData(BaseModel):
    feature1: float

@app.post("/predict")
def predict(data: InputData):
    input_features = [[data.feature1]]  # Must be 2D for sklearn
    prediction = model.predict(input_features)
    return {"prediction": prediction[0]}