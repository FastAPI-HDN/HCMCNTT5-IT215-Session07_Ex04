from fastapi import FastAPI, HTTPException, Request, status
from fastapi.responses import JSONResponse
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

app = FastAPI(title="API Lịch Sử Thanh Toán Đơn Hàng - Bộ Phận Kế Toán")

orders_list = [
    {"id": 1, "code": "SP001", "payment_status": "PAID", "method": "BANK_TRANSFER"},
    {"id": 2, "code": "SP002", "payment_status": "UNPAID", "method": "NONE"}
]

orders_dict = {order["id"]: order for order in orders_list}

@app.exception_handler(Exception)
def global_exception_handler(request: Request, exc: Exception):
    logger.error(f"Lỗi nghiêm trọng tại đường dẫn {request.url.path}: {str(exc)}", exc_info=True)
    return JSONResponse(
        status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
        content={
            "error": "Internal Server Error",
            "message": "Đã có lỗi hệ thống xảy ra. Vui lòng liên hệ bộ phận kỹ thuật để được hỗ trợ."
        }
    )

@app.get("/orders/{order_id}/payment")
def get_order_payment(order_id: int):
    try:
        if order_id == -1:
            crash_test = 10 / 0
            
        order = orders_dict.get(order_id)
        
        if not order:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"Đơn hàng với ID {order_id} không tồn tại trên hệ thống."
            )
            
        return {
            "id": order["id"],
            "payment_status": order["payment_status"],
            "method": order["method"]
        }

    except HTTPException as http_exc:
        raise http_exc
    except Exception as system_exc:
        raise system_exc