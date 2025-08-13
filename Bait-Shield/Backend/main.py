from fastapi import FastAPI
from pydantic import BaseModel
from model import get_prediction

app = FastAPI()

class URLRequest(BaseModel):
    url: str

@app.get("/")
def read_root():
    return {"message": "Bait Shield Analysis API is running."}

@app.post("/analyze")
def analyze_url(request: URLRequest):
    """
    Analyzes a URL and returns its safety status.
    """
    url_to_check = request.url
    print(f"Received request to analyze URL: {url_to_check}")

    status = get_prediction(url_to_check)
    
    print(f"Analysis result: {status}")
    
    return {"url": url_to_check, "status": status}