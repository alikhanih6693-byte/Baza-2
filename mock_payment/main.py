from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import random
import asyncio

app = FastAPI(title="Mock Payment Service", version="1.0")


class PayRequest(BaseModel):
    payment_id: int
    amount: float


@app.get("/")
async def root():
    return {"message": "Mock Payment Service is running"}


@app.get("/health")
async def health_check():
    return {"status": "healthy"}


@app.post("/pay")
async def process_payment(request: PayRequest):
    # Simulate some processing time
    await asyncio.sleep(0.5)

    # Randomly simulate payment success/failure for testing
    # 80% success rate
    if random.random() < 0.8:
        return {
            "status": "success",
            "payment_id": request.payment_id,
            "amount": request.amount,
            "transaction_id": f"txn_{random.randint(100000, 999999)}",
            "message": "Payment processed successfully"
        }
    else:
        raise HTTPException(
            status_code=400,
            detail={
                "status": "failed",
                "payment_id": request.payment_id,
                "error": "Insufficient funds or card declined"
            }
        )


@app.get("/payments/{payment_id}")
async def get_payment_status(payment_id: int):
    # Mock payment status lookup
    return {
        "payment_id": payment_id,
        "status": random.choice(["pending", "completed", "failed"]),
        "last_updated": "2024-01-01T12:00:00Z"
    }