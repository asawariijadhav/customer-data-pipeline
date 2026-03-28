from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session
from database import engine, Base, SessionLocal
from models.customer import Customer
from services.ingestion import fetch_all_customers, upsert_customers
import time

app = FastAPI()

# Wait for DB to be ready
time.sleep(5)

# Create tables
Base.metadata.create_all(bind=engine)


# Root API
@app.get("/")
def read_root():
    return {"message": "FastAPI running"}


# DB session
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


# Ingest API
@app.post("/api/ingest")
def ingest_data(db: Session = Depends(get_db)):
    customers = fetch_all_customers()
    count = upsert_customers(db, customers)

    return {
        "status": "success",
        "records_processed": count
    }


# ✅ Get customers API (Pagination)
@app.get("/api/customers")
def get_customers(page: int = 1, limit: int = 5, db: Session = Depends(get_db)):
    offset = (page - 1) * limit

    customers = db.query(Customer).offset(offset).limit(limit).all()

    result = []
    for c in customers:
        result.append({
            "customer_id": c.customer_id,
            "first_name": c.first_name,
            "last_name": c.last_name,
            "email": c.email,
            "phone": c.phone,
            "address": c.address,
            "account_balance": c.account_balance,
            "created_at": str(c.created_at),
            "date_of_birth": str(c.date_of_birth)
        })

    return {
        "page": page,
        "limit": limit,
        "data": result
    }