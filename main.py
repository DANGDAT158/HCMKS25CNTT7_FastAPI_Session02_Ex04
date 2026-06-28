# Phần 1: Phân tích Input/Output
# 1. Input của bài toán là gì?

# Input gồm:

# Danh sách sách:
# books = [
#     {"id": 1, "title": "Python Basic", "quantity": 12},
#     {"id": 2, "title": "FastAPI Beginner", "quantity": 3},
#     {"id": 3, "title": "Clean Code", "quantity": 5},
#     {"id": 4, "title": "Database Design", "quantity": 0},
#     {"id": 5, "title": "Web API Design", "quantity": 20}
# ]
# Người dùng gửi yêu cầu:
# GET /books/low-stock
# 2. Output mong muốn là gì?

# API trả về các sách có số lượng tồn kho nhỏ hơn hoặc bằng 5.

# Nếu có dữ liệu:

# {
#     "message": "Danh sách sách sắp hết hàng",
#     "data": [
#         {
#             "id": 2,
#             "title": "FastAPI Beginner",
#             "quantity": 3
#         },
#         {
#             "id": 3,
#             "title": "Clean Code",
#             "quantity": 5
#         },
#         {
#             "id": 4,
#             "title": "Database Design",
#             "quantity": 0
#         }
#     ]
# }

# Nếu không có sách nào sắp hết hàng:

# {
#     "message": "Không có sách nào sắp hết hàng",
#     "data": []
# }
# 3. Điều kiện xác định sách sắp hết hàng

# Một quyển sách được xem là sắp hết hàng khi:

# quantity <= 5

# Ngoài ra:

# Nếu thiếu trường quantity thì bỏ qua.
# Nếu quantity < 0 thì xem là dữ liệu không hợp lệ và bỏ qua.
# Phần 2: Đề xuất các giải pháp
# Giải pháp 1: Sử dụng vòng lặp for

# Duyệt từng phần tử trong danh sách.

# Kiểm tra có trường quantity hay không.
# Kiểm tra quantity >= 0.
# Nếu quantity <= 5 thì thêm vào danh sách kết quả.

# Ưu điểm

# Dễ đọc.
# Dễ thêm điều kiện.
# Dễ xử lý dữ liệu lỗi.

# Nhược điểm

# Code dài hơn.
# Giải pháp 2: Sử dụng List Comprehension

# Ví dụ:

# low_stock = [
#     book for book in books
#     if "quantity" in book
#     and book["quantity"] >= 0
#     and book["quantity"] <= 5
# ]

# Ưu điểm

# Code ngắn gọn.
# Thực hiện nhanh.

# Nhược điểm

# Khó đọc khi có nhiều điều kiện.
# Khó mở rộng nếu xử lý nhiều nghiệp vụ.
# Phần 3: So sánh và lựa chọn giải pháp
# Tiêu chí             | Vòng lặp for  |  List Comprehension
# Độ dễ hiểu	       | Cao	       |  Trung bình
# Độ ngắn gọn	       | Trung bình	   |  Cao
# Dễ xử lý bẫy dữ liệu | Cao	       |  Trung bình
# Dễ bảo trì	       | Cao	       |  Trung bình
# Giải pháp được chọn

# Chọn vòng lặp for.

# Lý do:

# Dễ hiểu đối với người mới học FastAPI.
# Dễ bổ sung điều kiện kiểm tra dữ liệu.
# Thuận tiện bảo trì và mở rộng chương trình sau này.
# Phần 4: Thiết kế các bước xử lý
# Khởi tạo ứng dụng FastAPI.
# Khai báo danh sách books.
# Tạo endpoint:
# GET /books/low-stock
# Khởi tạo danh sách low_stock.
# Duyệt từng quyển sách trong books.
# Nếu sách không có trường quantity thì bỏ qua.
# Nếu quantity < 0 thì bỏ qua.
# Nếu quantity <= 5 thì thêm vào danh sách kết quả.
# Nếu danh sách kết quả rỗng thì trả về:
# {
#     "message": "Không có sách nào sắp hết hàng",
#     "data": []
# }
# Nếu có dữ liệu thì trả về:
# {
#     "message": "Danh sách sách sắp hết hàng",
#     "data": [...]
# }

from fastapi import FastAPI

app = FastAPI()

books = [
    {"id": 1, "title": "Python Basic", "quantity": 12},
    {"id": 2, "title": "FastAPI Beginner", "quantity": 3},
    {"id": 3, "title": "Clean Code", "quantity": 5},
    {"id": 4, "title": "Database Design", "quantity": 0},
    {"id": 5, "title": "Web API Design", "quantity": 20},
    {"id": 6, "title": "Java Basic"},
    {"id": 7, "title": "Spring Boot", "quantity": -2}
]


@app.get("/books/low-stock")
def get_low_stock_books():
    low_stock = []

    for book in books:
        if "quantity" not in book:
            continue

        if book["quantity"] < 0:
            continue

        if book["quantity"] <= 5:
            low_stock.append(book)

    if len(low_stock) == 0:
        return {
            "message": "Không có sách nào sắp hết hàng",
            "data": []
        }

    return {
        "message": "Danh sách sách sắp hết hàng",
        "data": low_stock
    }