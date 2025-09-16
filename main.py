from fastapi import FastAPI, UploadFile, File
from fastapi.responses import JSONResponse
from PIL import Image
import io
import random

# Initialize FastAPI app
app = FastAPI(
    title="Cattle & Buffalo Breed Recognition API",
    description="Upload an image of a cow or buffalo and get breed prediction.",
    version="1.0"
)

# Example breeds (India)
breeds = [
    "Gir Cow", "Sahiwal Cow", "Kangayam Cow", "Red Sindhi Cow",
    "Murrah Buffalo", "Jaffarabadi Buffalo", "Mehsana Buffalo", "Bhadawari Buffalo"
]

# Dummy prediction function
def predict_breed_dummy(image: Image.Image):
    """
    Returns a random breed with confidence for demonstration purposes.
    Later, this will be replaced with the real AI model prediction.
    """
    breed = random.choice(breeds)
    confidence = round(random.uniform(0.7, 0.99), 2)
    return {"breed": breed, "confidence": confidence}

# Root endpoint
@app.get("/")
def home():
    return {"message": "Welcome to Cattle & Buffalo Breed Recognition API"}

# Prediction endpoint
@app.post("/predict")
async def predict(file: UploadFile = File(...)):
    try:
        # Read uploaded image
        image_bytes = await file.read()
        image = Image.open(io.BytesIO(image_bytes))
        
        # Dummy prediction
        result = predict_breed_dummy(image)
        
        return JSONResponse(content=result)
    
    except Exception as e:
        return JSONResponse(content={"error": str(e)}, status_code=400)
