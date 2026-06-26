"""
from fastapi import FastAPI

app = FastAPI()

students = [
    {"id": 1, "name": "An"},
    {"id": 2, "name": "Binh"},
    {"id": 3, "name": "Cuong"},
]

# LỖI 1: Endpoint sai yêu cầu nghiệp vụ
# Khách hàng yêu cầu: GET /students (danh sách)
# Nhưng code đang là /student (thiếu "s")
@app.get("/student")
def get_student():

    # LỖI 2: Chỉ trả về 1 phần tử đầu tiên
    # Không đúng nghiệp vụ "lấy danh sách sinh viên"
    return students[0]
"""

from fastapi import FastAPI

app = FastAPI()

# Danh sách sinh viên (mock data)
students = [
    {"id": 1, "name": "An"},
    {"id": 2, "name": "Binh"},
    {"id": 3, "name": "Cuong"},
]

# Endpoint đúng theo yêu cầu: GET /students
@app.get("/students")
def get_students():
    """
    Trả về toàn bộ danh sách sinh viên
    """
    return students