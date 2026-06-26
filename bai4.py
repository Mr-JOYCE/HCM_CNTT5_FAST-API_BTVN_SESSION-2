"""
PHẦN 1: PHÂN TÍCH INPUT/OUTPUT

1. INPUT CỦA BÀI TOÁN LÀ GÌ?
   ✓ Danh sách sách (books) với các trường: id, title, quantity
   ✓ Một số sách có thể thiếu trường quantity hoặc có quantity âm
   
   Ví dụ:
   [
       {"id": 1, "title": "Python Basic", "quantity": 12},
       {"id": 2, "title": "FastAPI Beginner", "quantity": 3},
       {"id": 3, "title": "Clean Code", "quantity": 5},
       {"id": 4, "title": "Database Design", "quantity": 0},
       {"id": 5, "title": "Web API Design", "quantity": 20},
       {"id": 6, "title": "Java Basic"},  # Thiếu quantity
       {"id": 7, "title": "Spring Boot", "quantity": -2}  # quantity âm
   ]

2. OUTPUT MỌI MUỐN LÀ GÌ?
   ✓ JSON response với 2 trường:
     - "message": Chuỗi thông báo
     - "data": Mảng chứa danh sách sách sắp hết hàng
   
   Khi có sách sắp hết hàng:
   {
       "message": "Danh sách sách sắp hết hàng",
       "data": [
           {"id": 2, "title": "FastAPI Beginner", "quantity": 3},
           {"id": 3, "title": "Clean Code", "quantity": 5},
           {"id": 4, "title": "Database Design", "quantity": 0}
       ]
   }
   
   Khi không có sách sắp hết hàng:
   {
       "message": "Không có sách nào sắp hết hàng",
       "data": []
   }

3. ĐIỀU KIỆN XÁC ĐỊNH SÁCH SẮP HẾT HÀNG:
   ✓ Điều kiện chính: quantity <= 5
   ✓ Điều kiện phụ (xử lý bẫy dữ liệu):
     - Phải có trường "quantity"
     - Giá trị quantity phải >= 0 (loại bỏ quantity âm)

PHẦN 2: ĐỀ XUẤT HAI GIẢI PHÁP

GIẢI PHÁP 1: SỬ DỤNG VÒNG LẶP FOR TRUYỀN THỐNG

Mô tả:
  - Duyệt qua từng phần tử của danh sách books
  - Kiểm tra điều kiện với if statement
  - Thêm vào danh sách kết quả (low_stock_books) nếu thỏa mãn
  - Xử lý exception với try-except

Mã giả:
  low_stock_books = []
  for book in books:
      try:
          if "quantity" in book and book["quantity"] >= 0 and book["quantity"] <= 5:
              low_stock_books.append(book)
      except:
          continue

Ưu điểm:
  ✓ Dễ hiểu, logic rõ ràng
  ✓ Dễ thêm log, debug khi cần
  ✓ Dễ mở rộng xử lý phức tạp

Nhược điểm:
  ✗ Code dài, tốn không gian
  ✗ Ít Pythonic
  ✗ Cần khởi tạo biến trước vòng lặp

GIẢI PHÁP 2: SỬ DỤNG LIST COMPREHENSION

Mô tả:
  - Tạo list mới bằng cú pháp list comprehension
  - Kết hợp điều kiện lọc trực tiếp trong biểu thức
  - Xử lý bẫy dữ liệu bằng các điều kiện AND

Mã giả:
  low_stock_books = [
      book for book in books
      if "quantity" in book and book["quantity"] >= 0 and book["quantity"] <= 5
  ]

Ưu điểm:
  ✓ Code ngắn gọn, Pythonic
  ✓ Tạo list hoàn toàn mới (không ảnh hưởng dữ liệu gốc)
  ✓ Dễ tích hợp vào biểu thức lớn hơn

Nhược điểm:
  ✗ Khó hiểu nếu điều kiện phức tạp
  ✗ Khó debug khi gặp lỗi
  ✗ Khó thêm log
  ✗ Không xử lý exception trong biểu thức

PHẦN 3: SO SÁNH VÀ LỰA CHỌN GIẢI PHÁP

┌─────────────────────┬──────────────────────────┬──────────────────────────┐
│ TIÊU CHÍ            │ VÒNG LẶP FOR             │ LIST COMPREHENSION       │
├─────────────────────┼──────────────────────────┼──────────────────────────┤
│ Độ dễ hiểu          │ ⭐⭐⭐⭐⭐ (Rất dễ)     │ ⭐⭐⭐⭐ (Dễ)            │
│ Độ ngắn gọn         │ ⭐⭐⭐ (Trung bình)      │ ⭐⭐⭐⭐⭐ (Rất gọn)     │
│ Xử lý bẫy dữ liệu  │ ⭐⭐⭐⭐ (Tốt)           │ ⭐⭐⭐⭐ (Tốt)           │
│ Dễ bảo trì          │ ⭐⭐⭐⭐ (Tốt)           │ ⭐⭐⭐ (Trung bình)      │
│ Dễ debug            │ ⭐⭐⭐⭐⭐ (Rất dễ)     │ ⭐⭐ (Khó)               │
│ Dễ mở rộng          │ ⭐⭐⭐⭐ (Tốt)           │ ⭐⭐⭐ (Trung bình)      │
└─────────────────────┴──────────────────────────┴──────────────────────────┘

GIẢI PHÁP ĐƯỢC CHỌN: LIST COMPREHENSION

Lý do:
  1. Code ngắn gọn, dễ đọc - chuẩn Python
  2. Điều kiện lọc không quá phức tạp, không cần debug phức tạp
  3. Xử lý bẫy dữ liệu đủ tốt với các điều kiện AND
  4. Phù hợp cho API đơn giản này
  5. Dễ bảo trì nếu logic không thay đổi nhiều
  
Khi nào chọn vòng lặp for:
  - Xử lý logic quá phức tạp
  - Cần thêm log/debug chi tiết
  - Cần xử lý exception riêng biệt
  - Performance quan trọng với dữ liệu rất lớn

PHẦN 4: THIẾT KẾ CÁC BƯỚC XỬ LÝ API

Luồng xử lý API GET /books/low-stock:

1. ✓ Khởi tạo FastAPI ứng dụng
2. ✓ Khai báo danh sách books (bao gồm các trường hợp bẫy dữ liệu)
3. ✓ Tạo endpoint GET /books/low-stock
4. ✓ Kiểm tra mỗi sách có trường "quantity" hay không
5. ✓ Kiểm tra sách có quantity >= 0 (loại bỏ quantity âm)
6. ✓ Lọc các sách có quantity <= 5 (sắp hết hàng)
7. ✓ Nếu không có kết quả → trả về message "Không có sách nào sắp hết hàng"
8. ✓ Nếu có kết quả → trả về message "Danh sách sách sắp hết hàng"
9. ✓ Luôn trả về JSON với cấu trúc {"message": "...", "data": [...]}
"""

from fastapi import FastAPI
from typing import List, Dict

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
def get_low_stock_books() -> Dict:
    low_stock_books = [
        book for book in books
        if "quantity" in book and book["quantity"] >= 0 and book["quantity"] <= 5
    ]
    
    if low_stock_books:
        return {
            "message": "Danh sách sách sắp hết hàng",
            "data": low_stock_books
        }
    else:
        return {
            "message": "Không có sách nào sắp hết hàng",
            "data": []
        }


def get_low_stock_books_alternative() -> Dict:
    low_stock_books = []
    
    for book in books:
        if "quantity" not in book:
            continue 
        
        if book["quantity"] < 0:
            continue  
        
        if book["quantity"] <= 5:
            low_stock_books.append(book)
    
    if low_stock_books:
        return {
            "message": "Danh sách sách sắp hết hàng",
            "data": low_stock_books
        }
    else:
        return {
            "message": "Không có sách nào sắp hết hàng",
            "data": []
        }