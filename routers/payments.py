from fastapi import APIRouter, HTTPException, Query
from pydantic import BaseModel
from typing import Optional
from datetime import datetime
from data.mock_data import payments, orders, users, next_payment_id
import uuid

router = APIRouter(prefix="/payments", tags=["Payments"])

PAYMENT_METHODS = ["credit_card", "debit_card", "paypal", "bank_transfer", "crypto"]
PAYMENT_STATUSES = ["pending", "completed", "failed", "refunded"]

class PaymentCreate(BaseModel):
    order_id: int
    user_id: int
    method: str

class PaymentUpdate(BaseModel):
    status: Optional[str] = None
    method: Optional[str] = None

@router.get("/", summary="List all payments")
def list_payments(user_id: Optional[int] = Query(None, description="Filter by user ID"),
                  status: Optional[str] = Query(None, description="Filter by status")):
    result = payments
    if user_id:
        result = [p for p in result if p["user_id"] == user_id]
    if status:
        result = [p for p in result if p["status"] == status]
    return {"data": result, "total": len(result)}

@router.get("/{payment_id}", summary="Get a payment by ID")
def get_payment(payment_id: int):
    payment = next((p for p in payments if p["id"] == payment_id), None)
    if not payment:
        raise HTTPException(status_code=404, detail=f"Payment {payment_id} not found")
    return payment

@router.post("/", status_code=201, summary="Create a payment for an order")
def create_payment(body: PaymentCreate):
    order = next((o for o in orders if o["id"] == body.order_id), None)
    if not order:
        raise HTTPException(status_code=404, detail=f"Order {body.order_id} not found")
    if not any(u["id"] == body.user_id for u in users):
        raise HTTPException(status_code=404, detail=f"User {body.user_id} not found")
    if body.method not in PAYMENT_METHODS:
        raise HTTPException(status_code=400, detail=f"Invalid method. Must be one of: {PAYMENT_METHODS}")
    if any(p["order_id"] == body.order_id and p["status"] == "completed" for p in payments):
        raise HTTPException(status_code=400, detail="Order already paid")
    new_payment = {
        "id": next_payment_id(),
        "order_id": body.order_id,
        "user_id": body.user_id,
        "amount": order["total"],
        "method": body.method,
        "status": "completed",
        "transaction_id": f"TXN-{str(uuid.uuid4())[:8].upper()}",
        "created_at": datetime.utcnow().isoformat(),
    }
    payments.append(new_payment)
    # auto-confirm the order
    order["status"] = "confirmed"
    return new_payment

@router.put("/{payment_id}", summary="Update a payment")
def update_payment(payment_id: int, body: PaymentUpdate):
    payment = next((p for p in payments if p["id"] == payment_id), None)
    if not payment:
        raise HTTPException(status_code=404, detail=f"Payment {payment_id} not found")
    if body.status and body.status not in PAYMENT_STATUSES:
        raise HTTPException(status_code=400, detail=f"Invalid status. Must be one of: {PAYMENT_STATUSES}")
    if body.method and body.method not in PAYMENT_METHODS:
        raise HTTPException(status_code=400, detail=f"Invalid method. Must be one of: {PAYMENT_METHODS}")
    if body.status:
        payment["status"] = body.status
    if body.method:
        payment["method"] = body.method
    return payment

@router.delete("/{payment_id}", summary="Refund / delete a payment")
def delete_payment(payment_id: int):
    payment = next((p for p in payments if p["id"] == payment_id), None)
    if not payment:
        raise HTTPException(status_code=404, detail=f"Payment {payment_id} not found")
    payments[:] = [p for p in payments if p["id"] != payment_id]
    return {"message": f"Payment {payment_id} deleted / refunded"}
