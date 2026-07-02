from enum import Enum

from fastapi import FastAPI, HTTPException, status
from pydantic import BaseModel

app = FastAPI()

orders_db = [
    {"id": 1, "customer_name": "Nguyen Van A", "status": "PENDING"},
    {"id": 2, "customer_name": "Tran Thi B", "status": "SHIPPING"}
]


# Enum quản lý trạng thái đơn hàng
class OrderStatus(str, Enum):
    PENDING = "PENDING"
    SHIPPING = "SHIPPING"
    DELIVERED = "DELIVERED"


# Request Model
class StatusUpdate(BaseModel):
    status: OrderStatus


@app.get("/orders/{order_id}")
def get_order(order_id: int):
    order = next((o for o in orders_db if o["id"] == order_id), None)

    if not order:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Order not found"
        )

    return order


@app.put("/orders/{order_id}/status", status_code=status.HTTP_200_OK)
def update_order_status(order_id: int, data: StatusUpdate):
    # Kiểm tra đơn hàng
    order = next((o for o in orders_db if o["id"] == order_id), None)

    if not order:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Order not found"
        )

    # Cập nhật trạng thái
    order["status"] = data.status.value

    return {
        "message": "Cập nhật thành công",
        "data": order
    }