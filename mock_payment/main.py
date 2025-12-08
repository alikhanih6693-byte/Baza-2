from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI(title="Mock Payment")

class PayReq(BaseModel):
    payment_id: int
    amount: float

@app.post("/pay")
async def pay(req: PayReq):
    # имитируем успешную оплату
    return {"status": "success", "payment_id": req.payment_id, "amount": req.amount}
