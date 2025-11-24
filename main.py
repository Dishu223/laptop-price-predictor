from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import joblib
import pandas as pd

# 1. Load the trained model
# We load it here so it stays in memory (RAM) and doesn't reload for every request.
try:
    model = joblib.load('model.joblib')
except:
    # If the file isn't found, we'll just print an error.
    # In production, this would crash the app, which is good (fail fast).
    model = None 

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# 2. Define the Input Format (The Bouncer)
class LaptopSpecs(BaseModel):
    Brand: str
    Processor: str
    RAM_GB: int
    Storage_GB: int
    GPU: str

    # This 'Config' class adds a sample example to the documentation
    class Config:
        json_schema_extra = {
            "example": {
                "Brand": "Dell",
                "Processor": "i5",
                "RAM_GB": 8,
                "Storage_GB": 512,
                "GPU": "RTX 3050"
            }
        }

@app.get("/")
def home():
    return {"message": "Laptop Price Predictor API is Running!"}

@app.post("/predict")
def predict_price(specs: LaptopSpecs):
    if not model:
        raise HTTPException(status_code=500, detail="Model not loaded")
    
    # 3. Convert input data into a DataFrame
    # Our model was trained on a DataFrame, so it expects column names, not just numbers.
    input_data = pd.DataFrame([specs.dict()])
    
    # 4. Make prediction
    try:
        prediction = model.predict(input_data)
        return {
            "estimated_price": round(prediction[0], 2),
            "currency": "INR",
            "status": "success"
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))