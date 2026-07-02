from fastapi import FastAPI, HTTPException

app = FastAPI()

orders_dict = {
    1: {"code": "SP001", "payment_status": "PAID", "method": "BANK_TRANSFER"},
    2: {"code": "SP002", "payment_status": "UNPAID", "method": "NONE"}
}

@app.get("/orders/{order_id}/payment")
def get_payment_history(order_id: int):
    try:
        if order_id == 0:
            x = 1 / 0

        order = orders_dict.get(order_id)

        if not order:
            raise HTTPException(status_code=404, detail=f"Không tìm thấy thông tin thanh toán cho đơn hàng có mã {order_id}")

        return {
            "payment_status": order["payment_status"],
            "method": order["method"]
        }
    
    except HTTPException as http_exc:
        raise http_exc

    except Exception as e:

        print(f"Log nội bộ (Không lộ ra ngoài) - Lỗi: {e}") 
        
        raise HTTPException(
            status_code=500, 
            detail="Hệ thống đang gặp sự cố. Vui lòng thử lại sau."
        )
