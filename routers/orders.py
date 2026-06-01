from fastapi import APIRouter, HTTPException, Query
from pydantic import BaseModel
from typing import Optional, List
from datetime import datetime
from data.mock_data import orders, users, products, next_order_id

router = APIRouter(prefix="/orders", tags=["Orders"])

ORDER_STATUSES = ["pending", "confirmed", "shipped", "delivered", "cancelled"]

class OrderCreate(BaseModel):
    user_id: int
    product_ids: List[int]

class OrderUpdate(BaseModel):
    status: Optional[str] = None
    product_ids: Optional[List[int]] = None

@router.get("/", summary="List all orders")
def list_orders(user_id: Optional[int] = Query(None, description="Filter by user ID"),
                status: Optional[str] = Query(None, description="Filter by status")):
    result = orders
    if user_id:
        result = [o for o in result if o["user_id"] == user_id]
    if status:
        result = [o for o in result if o["status"] == status]
    return {"data": result, "total": len(result)}

@router.get("/{order_id}", summary="Get an order by ID")
def get_order(order_id: int):
    order = next((o for o in orders if o["id"] == order_id), None)
    if not order:
        raise HTTPException(status_code=404, detail=f"Order {order_id} not found")
    return order

@router.post("/", status_code=201, summary="Create a new order")
def create_order(body: OrderCreate):
    if not any(u["id"] == body.user_id for u in users):
        raise HTTPException(status_code=404, detail=f"User {body.user_id} not found")
    total = 0.0
    for pid in body.product_ids:
        product = next((p for p in products if p["id"] == pid), None)
        if not product:
            raise HTTPException(status_code=404, detail=f"Product {pid} not found")
        total += product["price"]
    new_order = {
        "id": next_order_id(),
        "user_id": body.user_id,
        "product_ids": body.product_ids,
        "total": round(total, 2),
        "status": "pending",
        "created_at": datetime.utcnow().isoformat(),
    }
    orders.append(new_order)
    return new_order

@router.put("/{order_id}", summary="Update an order")
def update_order(order_id: int, body: OrderUpdate):
    order = next((o for o in orders if o["id"] == order_id), None)
    if not order:
        raise HTTPException(status_code=404, detail=f"Order {order_id} not found")
    if body.status and body.status not in ORDER_STATUSES:
        raise HTTPException(status_code=400, detail=f"Invalid status. Must be one of: {ORDER_STATUSES}")
    if body.status:
        order["status"] = body.status
    if body.product_ids is not None:
        total = 0.0
        for pid in body.product_ids:
            product = next((p for p in products if p["id"] == pid), None)
            if not product:
                raise HTTPException(status_code=404, detail=f"Product {pid} not found")
            total += product["price"]
        order["product_ids"] = body.product_ids
        order["total"] = round(total, 2)
    return order

@router.delete("/{order_id}", summary="Cancel/delete an order")
def delete_order(order_id: int):
    order = next((o for o in orders if o["id"] == order_id), None)
    if not order:
        raise HTTPException(status_code=404, detail=f"Order {order_id} not found")
    orders[:] = [o for o in orders if o["id"] != order_id]
    return {"message": f"Order {order_id} deleted"}
