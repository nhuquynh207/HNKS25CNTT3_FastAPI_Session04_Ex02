# 1. Endpoint hiện tại có Path Parameter không?
# Có. Endpoint /orders/status/{status} có 1 Path Parameter là {status}.

# 2. Path Parameter trong bài này là gì?
# Là status.

# 3. Khi gọi /orders/status/pending, biến status nhận giá trị gì?
# Biến status nhận giá trị "pending".

# 4. Vì sao API hiện tại trả về sai dữ liệu?
# Vì API không sử dụng biến status để lọc đơn hàng,
# mà trả về toàn bộ danh sách orders.

# 5. Dòng code nào đang khiến API bỏ qua giá trị status?
# Dòng: return orders
# Vì dòng này trả về toàn bộ danh sách orders và không kiểm tra status.
from fastapi import FastAPI
app = FastAPI()
orders = [
    {"id": 1, "customer_name": "Nguyễn Văn An", "total": 250000, "status": "pending"},
    {"id": 2, "customer_name": "Trần Thị Bình", "total": 500000, "status": "paid"},
    {"id": 3, "customer_name": "Lê Văn Cường", "total": 150000, "status": "cancelled"},
    {"id": 4, "customer_name": "Phạm Thị Dung", "total": 320000, "status": "pending"}
]
@app.get("/orders/status/{status}")
def get_orders_by_status(status: str):
    result = []
    for i in orders:
        if i["status"] == status:
            result.append(i)
    return result