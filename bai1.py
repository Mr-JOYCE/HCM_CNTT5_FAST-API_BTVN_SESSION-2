"""
PHÂN TÍCH LỖI:

Mã nguồn ban đầu:

@app.get("/getStudents")
def get_students():
    return "Danh sach sinh vien: " + str(students)

1. Lỗi về kiểu dữ liệu trả về
- API trả về một chuỗi (String) thay vì danh sách JSON.
- Hàm str(students) chỉ chuyển List Python thành chuỗi ký tự.
- Frontend mong muốn nhận được JSON Array để có thể duyệt và hiển thị dữ liệu.

Ví dụ Response hiện tại:

"Danh sach sinh vien: ['An', 'Binh', 'Cuong']"

=> Đây không phải JSON Array.

2. Lỗi về thiết kế Endpoint
- Endpoint sử dụng "/getStudents".
- Trong RESTful API không nên đặt tên bằng động từ (get, add, delete...).
- HTTP Method GET đã thể hiện hành động lấy dữ liệu.
- Endpoint nên biểu diễn tài nguyên.

Sai:
GET /getStudents

Đúng:
GET /students

3. Lỗi trong cách xử lý dữ liệu
- Chương trình sử dụng phép nối chuỗi (+) để trả dữ liệu.
- Việc nối chuỗi làm mất cấu trúc dữ liệu gốc.
- FastAPI có khả năng tự động chuyển List hoặc Dictionary sang JSON,
  vì vậy không cần dùng str().

4. Hướng khắc phục
- Đổi endpoint thành /students theo chuẩn RESTful.
- Trả về trực tiếp danh sách students.
- Không sử dụng str().
- Không nối chuỗi khi trả dữ liệu.
- Để FastAPI tự động chuyển đổi dữ liệu sang JSON.

Kết quả mong muốn:

[
    "An",
    "Binh",
    "Cuong"
]
"""

from fastapi import FastAPI

app = FastAPI()

students = [
    "An",
    "Binh",
    "Cuong"
]

@app.get("/students")
def get_students():
    # Trả về danh sách sinh viên dưới dạng JSON Array
    return students