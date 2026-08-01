from fastapi import FastAPI, UploadFile, File, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import uvicorn
import sys
import os

# Add the parent directory to sys.path to import the model module
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from model.inference import predict_image

app = FastAPI(title="Waste Segregation Bot API", version="1.0.0")

# Enable CORS so the frontend can communicate with the backend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"], # In production, restrict this to the frontend URL
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class PredictionResponse(BaseModel):
    category: str
    message: str

@app.get("/")
def read_root():
    return {"message": "Welcome to the Waste Segregation Bot API. Use /predict to classify an image."}

@app.post("/predict", response_model=PredictionResponse)
async def predict(file: UploadFile = File(...)):
    """
    Accepts an image file and returns the predicted waste category.
    """
    if not file.content_type.startswith("image/"):
        raise HTTPException(status_code=400, detail="File provided is not an image.")

    try:
        image_bytes = await file.read()
        predicted_class = predict_image(image_bytes)
        
        return PredictionResponse(
            category=predicted_class,
            message="Successfully classified the image."
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"An error occurred during prediction: {str(e)}")

if __name__ == "__main__":
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)
