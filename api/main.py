from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session
from .database import SessionLocal
import pandas as pd

app = FastAPI(title="Medical Telegram Analytics API")

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.get("/api/reports/top-products")
def top_products(limit: int = 10, db: Session = Depends(get_db)):
    # Simple keyword extraction logic or query from a dedicated mart
    query = "SELECT message_text FROM fct_messages WHERE message_text IS NOT NULL"
    df = pd.read_sql(query, db.bind)
    # logic to count words (e.g., paracetamol, etc.)
    return {"top_mentions": "Sample data based on DB query"}

@app.get("/api/reports/visual-content")
def visual_stats(db: Session = Depends(get_db)):
    query = "SELECT image_category, COUNT(*) FROM fct_image_detections GROUP BY 1"
    return pd.read_sql(query, db.bind).to_dict()